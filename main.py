import asyncio
import argparse
import os
import re
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin, urlparse
from termcolor import colored
from playwright.async_api import async_playwright
import json

class WebCrawler:
    def __init__(self, url, max_depth, output_dir="output"):
        self.url = url
        self.max_depth = max_depth
        self.output_dir = output_dir
        self.links = set()
        self.jsfiles = set()
        self.visited_urls = set()
        self.browser = None
        self.page = None
        self.total_pages_crawled = 0
        self.total_pages_skipped = 0
        self.filename_url_mapping = {}  # Dictionary to store filename to URL mapping
        
        # Create output directory structure
        self.homepage_name = self._get_homepage_name(url)
        self.base_output_dir = Path(output_dir) / self.homepage_name
        self.base_output_dir.mkdir(parents=True, exist_ok=True)
        
    def _get_homepage_name(self, url):
        """Extract homepage name from URL for folder naming"""
        parsed = urlparse(url)
        domain = parsed.netloc
        # Remove www. prefix if present
        if domain.startswith('www.'):
            domain = domain[4:]
        return domain
    
    def print_banner(self):
        print("-" * 80)
        print(colored(f"Recursive Web Crawler starting at {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", 'cyan', attrs=['bold']))
        print("-" * 80)
        print(f"[*] URL".ljust(20, " "), ":", self.url)
        print(f"[*] Max Depth".ljust(20, " "), ":", self.max_depth)
        print(f"[*] Output Directory".ljust(20, " "), ":", self.base_output_dir)
        print("-" * 80)

    async def start_crawling(self):
        """Initialize Playwright and start crawling"""
        async with async_playwright() as p:
            self.browser = await p.chromium.launch(headless=True)
            
            # Create browser context with Traditional Chinese (zh-TW) language preference
            context = await self.browser.new_context(
                locale='zh-TW',
                extra_http_headers={
                    'Accept-Language': 'zh-TW,zh;q=0.9,en-US;q=0.8,en;q=0.7'
                }
            )
            
            self.page = await context.new_page()
            
            # Set user agent to avoid being blocked
            await self.page.set_extra_http_headers({
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
                'Accept-Language': 'zh-TW,zh;q=0.9,en-US;q=0.8,en;q=0.7'
            })
            
            # Set language preference cookie if needed (for sites that use cookies for language)
            parsed_url = urlparse(self.url)
            domain = parsed_url.netloc
            await context.add_cookies([{
                'name': 'lang',
                'value': 'zh-TW',
                'domain': domain,
                'path': '/'
            }])
            
            await self.crawl(self.url, depth=1)
            
            await context.close()
            await self.browser.close()

    async def crawl(self, url, depth):
        """Recursively crawl URLs"""
        if depth > self.max_depth or url in self.visited_urls:
            return

        # Check if PDF file already exists for this URL
        filename = self._url_to_filename(url)
        pdf_filepath = self.base_output_dir / f"{filename}.pdf"
        
        if pdf_filepath.exists():
            print(f"[⏭️] Skipping {url} - PDF already exists: {pdf_filepath.name}")
            # Still mark as visited and add to mapping
            self.visited_urls.add(url)
            self.filename_url_mapping[f"{filename}.pdf"] = url
            self.total_pages_skipped += 1
            
            # Still need to extract links from this page to continue crawling
            try:
                # Navigate to the page to extract links (but don't save PDF)
                await self.page.goto(url, wait_until='networkidle', timeout=30000)
                await asyncio.sleep(2)
                
                # Extract links and other resources
                links = await self.extract_resources(url)
                
                # Continue crawling if not at max depth
                if depth < self.max_depth:
                    # Get all unvisited links from the current page
                    current_page_links = []
                    for link in links:
                        if link and link.startswith('http') and self._is_same_domain(link, self.url):
                            if link not in self.visited_urls:
                                current_page_links.append(link)
                    
                    # Crawl all unvisited links from this page
                    for link in current_page_links:
                        await self.crawl(link, depth + 1)
                        
            except Exception as e:
                print(f"[-] Error extracting links from skipped page {url}: {e}")
            
            return

        self.visited_urls.add(url)
        self.total_pages_crawled += 1
        print(f"[+] Crawling: {url} (depth: {depth}) - Page {self.total_pages_crawled}")

        try:
            # Navigate to the page
            await self.page.goto(url, wait_until='networkidle', timeout=30000)
            
            # Wait a bit for dynamic content to load
            await asyncio.sleep(2)
            
            # Save the page content
            await self.save_page_content(url)
            
            # Extract links and other resources
            links = await self.extract_resources(url)
            
            # Continue crawling if not at max depth
            if depth < self.max_depth:
                # Get all unvisited links from the current page
                current_page_links = []
                for link in links:
                    if link and link.startswith('http') and self._is_same_domain(link, self.url):
                        if link not in self.visited_urls:
                            current_page_links.append(link)
                
                # Crawl all unvisited links from this page
                for link in current_page_links:
                    await self.crawl(link, depth + 1)
                        
        except Exception as e:
            print(f"[-] Error crawling {url}: {e}")

    async def save_page_content(self, url):
        """Save the page content to PDF files"""
        try:
            # Create filename from URL
            filename = self._url_to_filename(url)
            
            # Save PDF content
            pdf_filepath = self.base_output_dir / f"{filename}.pdf"
            await self.page.pdf(path=str(pdf_filepath), format='A4')
            
            # Store the filename to URL mapping
            self.filename_url_mapping[f"{filename}.pdf"] = url
            
            print(f"[+] Saved PDF: {pdf_filepath}")
            
        except Exception as e:
            print(f"[-] Error saving page content for {url}: {e}")

    def _url_to_filename(self, url):
        """Convert URL to a safe filename"""
        parsed = urlparse(url)
        path = parsed.path.strip('/')
        if not path:
            path = 'index'
        
        # Include query parameters to differentiate URLs with same path but different IDs
        if parsed.query:
            # Convert query parameters to filename-safe format
            query_safe = re.sub(r'[<>:"/\\|?*&=]', '_', parsed.query)
            query_safe = re.sub(r'_+', '_', query_safe)  # Replace multiple underscores with single
            filename = f"{path}_{query_safe}"
        else:
            filename = path
        
        # Replace unsafe characters
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        filename = re.sub(r'_+', '_', filename)  # Replace multiple underscores with single
        
        # Limit length
        if len(filename) > 100:
            filename = filename[:100]
            
        return filename

    async def extract_resources(self, url):
        """Extract links, subdomains, and JS files from the page"""
        try:
            # Get all links
            links = await self.page.eval_on_selector_all('a[href]', '''
                (elements) => elements.map(el => el.href)
            ''')
            
            # Get all script sources
            scripts = await self.page.eval_on_selector_all('script[src]', '''
                (elements) => elements.map(el => el.src)
            ''')
            
            # Process links - only keep same domain URLs
            for link in links:
                if link and link.startswith('http'):
                    # Only add links from the same domain (no third-party sites)
                    if self._is_same_domain(link, self.url):
                        if link not in self.links:
                            self.links.add(link)
                    # Note: We no longer collect external subdomains/third-party sites
            
            # Process JS files - only keep same domain JS files
            for script in scripts:
                if script and script.startswith('http'):
                    # Only add JS files from the same domain
                    if self._is_same_domain(script, self.url):
                        if script not in self.jsfiles:
                            self.jsfiles.add(script)
            
            # Return the links for crawling
            return links
                    
        except Exception as e:
            print(f"[-] Error extracting resources from {url}: {e}")
            return []

    def _is_same_domain(self, url1, url2):
        """Check if two URLs belong to the same domain (including subdomains)"""
        parsed1 = urlparse(url1)
        parsed2 = urlparse(url2)
        
        # Get the main domain (remove www. prefix if present)
        domain1 = parsed1.netloc
        domain2 = parsed2.netloc
        
        if domain1.startswith('www.'):
            domain1 = domain1[4:]
        if domain2.startswith('www.'):
            domain2 = domain2[4:]
        
        # Check if they share the same main domain
        # This allows subdomains like blog.example.com and api.example.com
        # but excludes third-party sites like youtube.com, facebook.com, etc.
        return domain1 == domain2 or domain1.endswith('.' + domain2) or domain2.endswith('.' + domain1)

    def save_urls_to_file(self):
        """Save all discovered URLs to a text file"""
        urls_file = self.base_output_dir / "discovered_urls.txt"
        
        with open(urls_file, 'w', encoding='utf-8') as f:
            f.write(f"Web Crawler Results for: {self.url}\n")
            f.write(f"Crawled at: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"Max Depth: {self.max_depth}\n")
            f.write(f"Total pages crawled: {self.total_pages_crawled}\n")
            f.write(f"Total pages skipped (already exist): {self.total_pages_skipped}\n")
            f.write(f"Total URLs visited: {len(self.visited_urls)}\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("VISITED URLs:\n")
            f.write("-" * 40 + "\n")
            for url in sorted(self.visited_urls):
                f.write(f"{url}\n")
            
            f.write("\nSAME DOMAIN LINKS:\n")
            f.write("-" * 40 + "\n")
            for link in sorted(self.links):
                f.write(f"{link}\n")
            
            f.write("\nSAME DOMAIN JAVASCRIPT FILES:\n")
            f.write("-" * 40 + "\n")
            for jsfile in sorted(self.jsfiles):
                f.write(f"{jsfile}\n")
        
        print(f"[+] URLs saved to: {urls_file}")
        
        # Save filename to URL mapping
        self.save_filename_correspondence()

    def save_filename_correspondence(self):
        """Save filename to URL mapping to JSON file"""
        correspondence_file = self.base_output_dir / "filename_correspondence.json"
        
        # Create a more detailed mapping with additional metadata
        correspondence_data = self.filename_url_mapping
        
        with open(correspondence_file, 'w', encoding='utf-8') as f:
            json.dump(correspondence_data, f, indent=2, ensure_ascii=False)
        
        print(f"[+] Filename correspondence saved to: {correspondence_file}")

    def print_results(self):
        """Print crawling results"""
        print("\n" + "=" * 80)
        print(colored("CRAWLING RESULTS", 'green', attrs=['bold']))
        print("=" * 80)
        
        print(f"[+] Total pages crawled: {self.total_pages_crawled}")
        print(f"[+] Total pages skipped (already exist): {self.total_pages_skipped}")
        print(f"[+] Total URLs visited: {len(self.visited_urls)}")
        print(f"[+] Same domain links discovered: {len(self.links)}")
        print(f"[+] Same domain JS files found: {len(self.jsfiles)}")
        print(f"[+] Note: Third-party sites (YouTube, Facebook, etc.) are excluded")
        
        if self.links:
            print(f"\n[+] Same Domain Links ({len(self.links)}):")
            for link in sorted(self.links):
                print(f"    {link}")
        
        if self.jsfiles:
            print(f"\n[+] Same Domain JS Files ({len(self.jsfiles)}):")
            for file in sorted(self.jsfiles):
                print(f"    {file}")

def get_user_input():
    """Get URL and depth from user input"""
    print(colored("🌐 Recursive Web Crawler", 'cyan', attrs=['bold']))
    print("=" * 50)
    
    url = input("Enter the homepage URL (e.g., https://example.com): ").strip()
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    while True:
        try:
            depth = int(input("Enter crawling depth (1-5 recommended): ").strip())
            if 1 <= depth <= 10:
                break
            else:
                print("Please enter a depth between 1 and 10.")
        except ValueError:
            print("Please enter a valid number.")
    
    return url, depth

def get_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description="Recursive Web Crawler with Playwright")
    parser.add_argument('-u', '--url', dest='url', help="Specify the URL, provide it along http/https")
    parser.add_argument('-d', '--depth', dest='depth', type=int, default=1, help="Specify the recursion depth limit (1-10)")
    parser.add_argument('-o', '--output', dest='output', default='output', help="Output directory")
    return parser.parse_args()

async def main():
    """Main function"""
    args = get_args()
    
    if args.url:
        url = args.url
        depth = args.depth
    else:
        url, depth = get_user_input()
    
    # Validate depth
    if not 1 <= depth <= 10:
        print("Depth must be between 1 and 10. Setting to 3.")
        depth = 3
    
    web_crawler = WebCrawler(url, depth, args.output)
    web_crawler.print_banner()
    
    print(colored("🚀 Starting crawler...", 'yellow'))
    await web_crawler.start_crawling()
    
    web_crawler.save_urls_to_file()
    web_crawler.print_results()
    
    print(f"\n✅ Crawling completed! Check the '{web_crawler.base_output_dir}' folder for results.")

if __name__ == "__main__":
    asyncio.run(main())

# Recursive Web Crawler

A powerful web crawler built with Python and Playwright that can recursively scrape websites, extract links, subdomains, and JavaScript files, and save all discovered pages to local files.

## Features

- 🌐 **Interactive Input**: Get URL and depth from user input or command line arguments
- 🔄 **Recursive Crawling**: Crawl websites to a specified depth
- 📁 **Organized Output**: Save scraped pages to `output/{homepage}/` folder structure
- 📄 **PDF Output**: Save pages as PDF files for easy sharing and archiving
- 📄 **URL Tracking**: Save all discovered URLs to a comprehensive text file
- 🔗 **Filename Mapping**: Save filename-to-URL correspondence in JSON format
- 🎭 **Playwright Integration**: Uses Playwright for better JavaScript rendering and dynamic content
- 🌐 **Language Support**: Automatically sets browser language to Traditional Chinese (zh-TW)
- 🛡️ **Smart Crawling**: Avoids duplicate visits and respects depth limits
- ⏭️ **Skip Existing Files**: Automatically skips URLs that already have PDF files
- 📊 **Detailed Reporting**: Provides comprehensive crawling statistics

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd recursive-web-crawler
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers**:
   ```bash
   playwright install chromium
   ```

## Usage

### Interactive Mode (Recommended)

Run the script without arguments to use interactive mode:

```bash
python main.py
```

You'll be prompted to enter:
- **Homepage URL**: The starting URL to crawl (e.g., `https://example.com`)
- **Crawling Depth**: How deep to crawl (1-10, recommended 1-5)

### Command Line Mode

You can also specify parameters directly:

```bash
# Basic usage
python main.py -u https://example.com -d 3

# With custom output directory
python main.py -u https://example.com -d 3 -o my_output
```

### Command Line Options

- `-u, --url`: Specify the URL to crawl
- `-d, --depth`: Specify crawling depth (1-10)
- `-o, --output`: Specify output directory (default: `output`)

## Output Structure

The crawler creates an organized output structure:

```
output/
└── example.com/
    ├── index.pdf               # Homepage content (PDF)
    ├── about.pdf               # About page content (PDF)
    ├── contact.pdf             # Contact page content (PDF)
    ├── discovered_urls.txt     # All discovered URLs and statistics
    ├── filename_correspondence.json  # Filename to URL mapping
    └── ...                     # More scraped pages (PDF)
```

### discovered_urls.txt Contents

The `discovered_urls.txt` file contains:
- Crawling metadata (URL, timestamp, depth, total URLs visited)
- All visited URLs
- All same-domain links discovered
- All same-domain JavaScript files discovered
- Note: Third-party sites (YouTube, Facebook, etc.) are excluded

### filename_correspondence.json Contents

The `filename_correspondence.json` file contains:
- **metadata**: Crawling information (timestamp, base URL, depth, file count)
- **filename_to_url**: Maps PDF filenames to their original URLs
- **url_to_filename**: Maps URLs to their corresponding PDF filenames

Example:
```json
{
  "metadata": {
    "crawled_at": "15/01/2025 14:30:25",
    "base_url": "https://example.com",
    "max_depth": 3,
    "total_pages_crawled": 25,
    "total_files": 25
  },
  "filename_to_url": {
    "index": "https://example.com/",
    "about": "https://example.com/about",
    "List.asp_ID_12": "https://example.com/List.asp?ID=12"
  },
  "url_to_filename": {
    "https://example.com/": "index",
    "https://example.com/about": "about",
    "https://example.com/List.asp?ID=12": "List.asp_ID_12"
  }
}
```

## Example Output

```
🌐 Recursive Web Crawler
==================================================
Enter the homepage URL (e.g., https://example.com): https://example.com
Enter crawling depth (1-5 recommended): 2

--------------------------------------------------------------------------------
Recursive Web Crawler starting at 15/01/2025 14:30:25
--------------------------------------------------------------------------------
[*] URL                : https://example.com
[*] Max Depth          : 2
[*] Output Directory   : output/example.com
--------------------------------------------------------------------------------

🚀 Starting crawler...
[+] Crawling: https://example.com (depth: 1)
[+] Saved PDF: output/example.com/index.pdf
[⏭️] Skipping https://example.com/about - PDF already exists: about.pdf
[+] Crawling: https://example.com/contact (depth: 2) - Page 2
[+] Saved PDF: output/example.com/contact.pdf
[+] URLs saved to: output/example.com/discovered_urls.txt
[+] Filename correspondence saved to: output/example.com/filename_correspondence.json

================================================================================
CRAWLING RESULTS
================================================================================
[+] Total pages crawled: 2
[+] Total pages skipped (already exist): 1
[+] Total URLs visited: 2
[+] Same domain links discovered: 12
[+] Same domain JS files found: 3
[+] Note: Third-party sites (YouTube, Facebook, etc.) are excluded

✅ Crawling completed! Check the 'output/example.com' folder for results.
```

## Features in Detail

### Smart URL Handling
- Automatically adds `https://` if protocol is missing
- Converts URLs to safe filenames
- Handles relative and absolute URLs

### Resource Extraction
- **Links**: All `<a href>` elements from the same domain
- **JavaScript Files**: All `<script src>` elements from the same domain
- **Domain Filtering**: Excludes third-party sites (YouTube, Facebook, etc.)

### File Output
- **PDF Files**: Print-ready PDF versions of each page
- **A4 Format**: Standard PDF format for easy printing and sharing
- **Clean Output**: Only PDF files for streamlined archiving
- **Unique Filenames**: URLs with query parameters (like ?ID=12) get unique filenames

### Safety Features
- Limits crawling to prevent infinite loops
- Respects depth limits
- Avoids duplicate URL visits
- Timeout handling for slow pages

### Output Organization
- Creates domain-specific folders
- Safe filename generation
- PDF-only output for easy sharing
- Comprehensive URL tracking
- Detailed statistics

## Requirements

- Python 3.7+
- Playwright
- BeautifulSoup4
- termcolor
- pathlib

## Troubleshooting

### Common Issues

1. **Playwright not installed**:
   ```bash
   playwright install chromium
   ```

2. **Permission errors**: Make sure you have write permissions in the output directory

3. **Slow crawling**: Reduce depth or add delays between requests

4. **Blocked by website**: The crawler uses a realistic user agent, but some sites may still block automated access

### Performance Tips

- Start with depth 1-2 for large websites
- Use depth 3-5 for smaller sites
- Monitor the output folder size for very large crawls

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues and enhancement requests!

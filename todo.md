# Web Crawler Project - TODO List

## ✅ Completed Tasks

- [x] **Rewrite web crawler with Playwright integration**
  - Replaced requests/BeautifulSoup with Playwright for better JavaScript rendering
  - Added async/await support for better performance
  - Implemented proper browser automation

- [x] **Add user input functionality**
  - Interactive mode for URL and depth input
  - Command line argument support
  - Input validation and error handling

- [x] **Implement organized output structure**
  - Create `output/{homepage}/` folder structure
  - Save scraped pages as PDF files only
  - Generate safe filenames from URLs
  - PDF-only output for streamlined archiving

- [x] **Add comprehensive URL tracking**
  - Save all discovered URLs to `discovered_urls.txt`
  - Track visited URLs, same-domain links, and JS files
  - Include crawling metadata and statistics
  - Exclude third-party sites (YouTube, Facebook, etc.)

- [x] **Create detailed documentation**
  - Comprehensive README.md with usage examples
  - Installation instructions
  - Troubleshooting guide

- [x] **Fix URL crawling issues**
  - Fixed filename generation for URLs with query parameters
  - Removed artificial 10-link limit that prevented full crawling
  - Added progress tracking for better visibility
  - Improved crawling logic to visit all discovered links

- [x] **Add filename correspondence tracking**
  - Save filename-to-URL mapping in JSON format
  - Include metadata about crawling session
  - Provide bidirectional mapping (filename→URL and URL→filename)
  - Easy lookup for finding which PDF corresponds to which webpage

- [x] **Add skip existing files functionality**
  - Check if PDF file already exists before crawling
  - Skip URLs that already have corresponding PDF files
  - Track skipped vs newly crawled pages
  - Improve efficiency by avoiding redundant downloads

- [x] **Add language preference support**
  - Set browser language to Traditional Chinese (zh-TW)
  - Configure Accept-Language header
  - Add language preference cookies
  - Ensure websites serve content in preferred language

## 🚀 Future Goals

### High Priority
- [ ] **Add rate limiting and delays**
  - Implement configurable delays between requests
  - Add rate limiting to avoid overwhelming servers
  - Respect robots.txt files

- [ ] **Enhance error handling**
  - Better timeout handling for slow pages
  - Retry mechanism for failed requests
  - Graceful handling of network errors

- [ ] **Add filtering options**
  - Filter by file type (HTML, PDF, images, etc.)
  - Exclude specific URL patterns
  - Include/exclude subdomains

### Medium Priority
- [ ] **Add data extraction features**
  - Extract specific data using CSS selectors
  - Save data in JSON/CSV format
  - Support for custom extraction rules

- [ ] **Improve performance**
  - Implement concurrent crawling with multiple browser instances
  - Add progress bars and ETA
  - Optimize memory usage for large crawls

- [ ] **Add configuration file support**
  - YAML/JSON configuration files
  - Default settings and profiles
  - Environment variable support

### Low Priority
- [ ] **Add web interface**
  - Simple web UI for configuration
  - Real-time crawling progress
  - Results visualization

- [ ] **Add database support**
  - Store results in SQLite/PostgreSQL
  - Query and analyze crawled data
  - Export functionality

- [ ] **Add advanced features**
  - Screenshot capture of pages
  - PDF generation of pages
  - Archive/backup functionality

## 🐛 Known Issues

- [ ] Some websites may block automated access
- [ ] Large websites can consume significant disk space
- [ ] Dynamic content may not be fully captured in some cases

## 📝 Notes

- Consider adding support for authentication
- Look into implementing sitemap.xml parsing
- Consider adding support for different output formats
- Research ways to handle JavaScript-heavy SPAs better

## 🔧 Technical Debt

- [ ] Add comprehensive unit tests
- [ ] Implement logging system
- [ ] Add type hints throughout the codebase
- [ ] Create Docker container for easy deployment

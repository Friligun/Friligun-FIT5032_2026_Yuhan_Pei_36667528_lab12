# FIT5032 Lab 12 Research Answers

## TTBF (Time to First Byte)

TTFB is the elapsed time from a browser request until the browser receives the first byte of the response. It includes connection setup, request processing and the time spent waiting for the server to begin responding. A lower TTFB improves the time at which the browser can start processing the document and is an important part of perceived loading performance.

### How to reduce TTFB

1. Use a CDN or edge cache so requests are served from a location close to the visitor.
2. Cache HTML and API responses with an appropriate `Cache-Control` policy, while invalidating cached content when a deployment changes.
3. Reduce server work before the first byte: optimise database queries, avoid unnecessary middleware, and precompute expensive data.
4. Keep connections warm and use HTTP/2 or HTTP/3, TLS session reuse, and connection pooling where the hosting platform supports them.
5. Reduce redirects and ensure DNS, TLS and hosting regions are configured for the target audience.
6. Measure before and after changes with Chrome DevTools, Lighthouse, WebPageTest or the Resource Timing API. Optimising JavaScript after the response arrives does not directly reduce TTFB.

Sources:

- https://web.dev/articles/ttfb
- https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming

## Hotlinking

Hotlinking is when another website embeds an asset hosted by your site, such as an image, video or download, instead of serving a copy from its own storage. Every visitor to the other site then consumes your bandwidth and may increase your hosting cost. It can also make your assets appear in a context you did not approve.

### How to prevent hotlinking

1. Enable hotlink protection in the CDN or object-storage service, blocking requests whose `Referer` is an unauthorised domain. Treat `Referer` checks as one layer because the header can be missing or altered.
2. Use signed URLs or short-lived tokens for private or expensive assets, so an external site cannot reuse a permanent public URL.
3. Store static assets behind a CDN with access rules, rate limits and an allowlist for trusted origins.
4. Keep sensitive or high-value files private and serve them through an authenticated application endpoint rather than a public asset URL.
5. Use lower-cost thumbnails, watermarks and monitoring for public images. CORS alone is not a reliable hotlink-prevention mechanism because it controls browser reads, not whether a server downloads an image.

For a static GitHub Pages site, there is no server-side `.htaccess` or application middleware. The practical controls are to avoid placing private assets on Pages, use a CDN/object store with signed URLs or hotlink protection for protected assets, and keep public repository assets low-cost.

Sources:

- https://developers.cloudflare.com/waf/tools/hotlink-protection/
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html

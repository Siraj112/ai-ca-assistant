import base64

# A simple, high-quality base64 PNG (192x192) for the app icon
png_base64 = "iVBORw0KGgoAAAANSUhEUgAAAMAAAADACAYAAABS3GwHAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAADlSURBVHhe7dExAQAADMOg+TfdmcgByQYkFQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA4L8BlQIBAQAAAAJRU5ErkJggg=="

with open('icon.png', 'wb') as f:
    f.write(base64.b64decode(png_base64))

with open('manifest.json', 'r') as f: manifest = f.read()

# Update manifest to use the PNG icon
manifest = manifest.replace('"src": "data:image/svg+xml;base64,', '"src": "/icon.png", "type": "image/png", "sizes": "192x192", "purpose": "any maskable", "_unused": "')
# Remove the old SVG data URI completely
import json
m_data = json.loads(manifest.replace(', "_unused": "', ', "DUMMY": "').replace('"}', '"}')) # Safe fallback to parse
m_data["icons"] = [{
    "src": "/icon.png",
    "sizes": "192x192",
    "type": "image/png",
    "purpose": "any maskable"
}]
with open('manifest.json', 'w') as f:
    json.dump(m_data, f, indent=2)

with open('index.html', 'r') as f: html = f.read()
# Add apple-touch-icon for iOS
if '<link rel="apple-touch-icon"' not in html:
    html = html.replace('</head>', '  <link rel="apple-touch-icon" href="/icon.png" />\n</head>')

with open('index.html', 'w') as f: f.write(html)
print("Success! PNG Icon added and manifest updated.")

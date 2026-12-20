"""Local stack only: copies components.json to /tmp with the library URLs pointed at the local library.

The checked-in components.json has placeholders for the header and footer URLs, which servers fill in.
"""

import json

LIBRARY = 'http://localhost:8081/library/'

with open('components.json') as source:
    components = json.load(source)

components['LibraryConfig'].update(
    css_host=LIBRARY + 'css/',
    js_host=LIBRARY + 'javascript/components/',
    default_header_url=LIBRARY + 'html/header.html',
    default_footer_url=LIBRARY + 'html/footer.html',
)

with open('/tmp/components.json', 'w') as target:
    json.dump(components, target, indent=2)

"""Local stack only (docker-compose.local.yml): gives every page a menu so preview and publish work.

Preview and publish use the menu of the nearest folder that has one. A fresh database has none,
so add an empty menu to the XML root. Build real menus with the Menu Editor. Safe to run again.
"""

from filemanager.models import Folder
from generator.constants import XML_FOLDER
from generator.models import Menu

xml_root = Folder.objects.get(folder_name=XML_FOLDER, parent=None)
_, created = Menu.objects.get_or_create(folder=xml_root, defaults={'menu': '[]'})
print('Added an empty fallback menu to the XML root' if created else 'Fallback menu already present')

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Replace Hero Honey Add-On emoji with honey.jpg thumbnail
hero_honey_old = '''        <div class="mt-4 bg-honeyLight rounded-2xl p-4 border border-honey/30 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="text-2xl">&#127855;</span>
            <div>
              <h4 class="font-bold text-sm text-forest">Pure Raw Honey Add-On</h4>
              <p class="text-xs text-soy">Natural sweetener option</p>
            </div>
          </div>
          <span class="font-bold text-forest text-sm">&#8358;5,000</span>
        </div>'''

hero_honey_new = '''        <div class="mt-4 bg-honeyLight rounded-2xl p-3.5 border border-honey/30 flex items-center justify-between gap-3">
          <div class="flex items-center gap-3">
            <div class="w-14 h-14 rounded-xl overflow-hidden bg-sand/70 shrink-0">
              <img src="honey.jpg" alt="Pure Raw Honey" class="w-full h-full object-cover" />
            </div>
            <div>
              <h4 class="font-bold text-sm text-forest">Pure Raw Honey Add-On</h4>
              <p class="text-xs text-soy">Natural sweetener option</p>
            </div>
          </div>
          <span class="font-bold text-forest text-sm shrink-0">&#8358;5,000</span>
        </div>'''

assert hero_honey_old in html, "hero_honey_old not found"
html = html.replace(hero_honey_old, hero_honey_new, 1)

# 2. Replace Menu Card 3 (Pure Raw Honey) placeholder with honey.jpg
menu_honey_old = '''            <div class="w-full h-48 rounded-2xl bg-honeyLight flex items-center justify-center text-5xl mb-5">
              &#127855;
            </div>'''

menu_honey_new = '''            <div class="w-full h-48 rounded-2xl overflow-hidden bg-honeyLight mb-5">
              <img src="honey.jpg" alt="Pure Raw Honey" class="w-full h-full object-cover hover:scale-105 transition duration-500" />
            </div>'''

assert menu_honey_old in html, "menu_honey_old not found"
html = html.replace(menu_honey_old, menu_honey_new, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated index.html with honey.jpg")
print("honey.jpg occurrences:", html.count('honey.jpg'))


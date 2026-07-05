I cannot directly attach files in this interface, but I have created a foolproof way for you to download it in one click. 

Copy the code block below, save it as `download.html` on your computer, and open it in any web browser. Clicking the button will instantly download the `design.md` file.

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Download design.md</title>
</head>
<body style="display:flex;justify-content:center;align-items:center;height:100vh;margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background-color:#f9fafb;">

    <a id="download-btn" href="#" style="display:inline-flex;align-items:center;gap:8px;padding:12px 24px;background-color:#111827;color:#ffffff;text-decoration:none;border-radius:8px;font-size:14px;font-weight:500;transition:background-color 0.2s;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
        Download design.md
    </a>

    <textarea id="markdown-content" style="display:none;">
# Design System & Philosophy

## 1. Core Philosophy

The visual identity of this portal is built on **restraint**. The interface should feel like a precision tool, not a marketing page. 

*   **Content as the Interface:** Student profiles are the only things that matter. UI elements (borders, inputs, chips) exist solely to structure and navigate this content. They should be felt, not seen.
*   **Anti-Decoration:** No gradients, no drop shadows, no bright accent colors, no illustrations. Depth is created solely through subtle border contrasts and background tone shifts.
*   **System-Native Aesthetic:** Borrowing from tools like Linear, Notion, and Raycast. We use the operating system's font stack to feel fast, familiar, and unbranded.
*   **Physical Whitespace:** Generous padding prevents cognitive overload. Elements breathe. The grid gaps and card padding are just as important as the content inside them.

---

## 2. Visual Language (Light Mode Baseline)

### Color
Strictly neutral. Zero hue.
*   **Surfaces:** `#FFFFFF` (white)
*   **Primary Text:** `#111827` (gray-900)
*   **Secondary Text:** `#6B7280` (gray-500)
*   **Muted Text / Placeholders:** `#9CA3AF` (gray-400)
*   **Borders:** `#E5E7EB` (gray-200)
*   **Interactive Emphasis (Selected Chips):** `#111827` bg, `#FFFFFF` text

### Typography
*   **Stack:** `font-sans` (Tailwind default: `-apple-system, BlinkMacSystemFont, "Segoe UI", ...`)
*   **Scale:** Small and dense. Base text is `text-sm` (14px). Metadata is `text-xs` (12px). Skill pills are `text-[11px]`.
*   **Weight:** `font-medium` (500) for names and active chips; `font-normal` (400) for everything else.

### Layout & Geometry
*   **Radius:** `rounded-lg` (8px) for structural elements (cards, inputs). `rounded-full` for circular avatars and pill-shaped tags.
*   **Borders:** Exactly `1px`. Never thicker. 
*   **Grid:** `auto-fit, minmax(240px, 1fr)`. Allows fluid reflow without abrupt breakpoint jumps.

---

## 3. Dark Mode Strategy

### Philosophy
Dark mode is not an afterthought or a simple color inversion. It must maintain the exact same visual weight and hierarchy as light mode. 

To achieve the "Linear/Notion" feel, **we do not use pure black (`#000000`)**. Pure black causes halation on OLED screens and harsh contrast. Instead, we use deep, desaturated grays to create a soft, atmospheric depth.

### The "Elevated Surface" Model
In dark mode, depth is defined by lightness, not darkness.
1.  **Base Canvas:** The deepest gray (`gray-950`).
2.  **Elevated Surfaces (Cards, Inputs, Nav):** Slightly lighter (`gray-900`). This makes cards subtly "float" above the background.
3.  **Pill/Tag Surfaces:** A middle-ground gray (`gray-800`) to separate them from the card background.

### Palette Mapping (Light → Dark)

| Element | Light Mode Class | Dark Mode Class |
| :--- | :--- | :--- |
| **Page Background** | `bg-white` | `dark:bg-gray-950` |
| **Nav Bar** | `border-gray-200` | `dark:border-gray-800` |
| **Card Background** | `bg-white` (implicit) | `dark:bg-gray-900` |
| **Card Border** | `border-gray-200` | `dark:border-gray-800` |
| **Card Hover Border**| `hover:border-gray-300` | `dark:hover:border-gray-700` |
| **Primary Text** | `text-gray-900` | `dark:text-gray-100` |
| **Secondary Text** | `text-gray-500` | `dark:text-gray-400` |
| **Muted Text** | `text-gray-400` | `dark:text-gray-500` |
| **Input Border** | `border-gray-200` | `dark:border-gray-800` |
| **Input Focus Ring**| `focus:ring-gray-900/5` | `dark:focus:ring-white/10` |
| **Skill Pill (bg)** | `bg-gray-50` | `dark:bg-gray-800` |
| **Skill Pill (text)**| `text-gray-500` | `dark:text-gray-400` |
| **Active Chip** | `bg-gray-900 text-white` | `dark:bg-gray-100 dark:text-gray-900` |
| **Inactive Chip** | `border-gray-200 text-gray-500 bg-white` | `dark:border-gray-700 dark:text-gray-400 dark:bg-gray-900` |
| **Empty State Icon** | `text-gray-300` | `dark:text-gray-700` |

---

## 4. Implementation Guide (Tailwind)

### 4.1 Tailwind Config
Ensure your `tailwind.config.js` is set to use the class strategy so HTMX swaps don't cause a full-page flash when toggling:

```javascript
module.exports = {
  darkMode: 'class',
  // ...
}
```

### 4.2 Base HTML (`base.html`)
The `dark` class should live on the `<html>` tag. To prevent a flash of light mode on page load (FOUC) for users who prefer dark mode, inject a tiny blocking script in `<head>` *before* Tailwind loads:

```html
<script>
  if (localStorage.theme === 'dark' || (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
    document.documentElement.classList.add('dark');
  }
</script>
```

*(Note: A toggle button can be added to the `<nav>` that simply runs `document.documentElement.classList.toggle('dark'); localStorage.theme = ...`)*

### 4.3 Example: Dark Mode applied to `_card_grid.html`

Here is how the card and chips from the previous deliverable look with dark mode classes seamlessly integrated:

```html
{# ── Filter chips ── #}
{% if all_skills %}
<div class="flex gap-2 overflow-x-auto pb-4 mb-6 -mx-1 px-1">
    {% for skill in all_skills %}
    <a href="#"
       hx-get="/?q={{ q|default:'' }}{% for s in active_skills %}{% if s != skill %}&skills={{ s }}{% endif %}{% endfor %}{% if skill not in active_skills %}&skills={{ skill }}{% endif %}"
       hx-target="#results"
       hx-swap="innerHTML"
       hx-push-url="true"
       class="flex-shrink-0 inline-flex items-center px-3 py-1.5 rounded-full text-xs font-medium transition-colors select-none
              {% if skill in active_skills %}
                  bg-gray-900 text-white dark:bg-gray-100 dark:text-gray-900
              {% else %}
                  border border-gray-200 text-gray-500 hover:border-gray-300 hover:text-gray-700 bg-white
                  dark:border-gray-700 dark:text-gray-400 dark:hover:border-gray-600 dark:hover:text-gray-300 dark:bg-gray-900
              {% endif %}"
    >{{ skill }}</a>
    {% endfor %}
</div>
{% endif %}

{# ── Card grid ── #}
{% if students %}
<div class="grid gap-4" style="grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));">
    {% for student in students %}
    <a href="{{ student.get_absolute_url }}" class="group block border border-gray-200 rounded-lg p-5 hover:border-gray-300 transition-colors
                                                                          dark:bg-gray-900 dark:border-gray-800 dark:hover:border-gray-700">
        <div class="flex items-start gap-3 mb-3">
            <img src="{{ student.photo.url }}" alt="{{ student.name }}" loading="lazy"
                 class="w-10 h-10 rounded-full object-cover flex-shrink-0 bg-gray-100 dark:bg-gray-800">
            <div class="min-w-0">
                <p class="text-sm font-medium text-gray-900 truncate dark:text-gray-100">{{ student.name }}</p>
                <p class="text-xs text-gray-400 mt-0.5 dark:text-gray-500">{{ student.batch }}</p>
            </div>
        </div>

        {% if student.skills_list %}
        <div class="flex flex-wrap gap-1 mb-2.5">
            {% for tag in student.skills_list|slice:":4" %}
            <span class="inline-block px-2 py-0.5 text-[11px] font-medium text-gray-500 bg-gray-50 rounded-md leading-tight
                         dark:text-gray-400 dark:bg-gray-800">{{ tag }}</span>
            {% endfor %}
        </div>
        {% endif %}

        <p class="text-xs text-gray-400 leading-relaxed line-clamp-1 dark:text-gray-500">{{ student.bio }}</p>
    </a>
    {% endfor %}
</div>
{% endif %}
```

### 4.4 HTMX Compatibility
Because dark mode is handled entirely via CSS classes on the root `<html>` element, **HTMX requires zero changes to its attributes.** 
When HTMX fetches a partial and swaps it into `#results`, the new HTML instantly inherits the `dark:` variants because the parent tree still contains the `dark` class. State is perfectly preserved across swaps.
    </textarea>

    <script>
        const markdownText = document.getElementById('markdown-content').value.trim();
        const blob = new Blob([markdownText], { type: 'text/markdown;charset=utf-8' });
        const url = URL.createObjectURL(blob);
        document.getElementById('download-btn').href = url;
    </script>
</body>
</html>
```
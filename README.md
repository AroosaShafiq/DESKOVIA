DESKOVIA

**Make Space. Make It Yours.**

DESKOVIA is a modern e-commerce web application for a premium workspace essentials brand. It offers thoughtfully designed desk products that help people create calm, organized, and inspiring workspaces.

---

## About the Brand

DESKOVIA is built around a simple idea: your workspace should do more than just hold your work — it should support focus, comfort, and personal style.

Unlike generic office-supply stores, DESKOVIA focuses on:

- **Curated essentials only** — no clutter, just useful products
- **Timeless design** — clean, minimal, and made to blend into any desk setup
- **Everyday comfort** — products that improve how you work, not just how your desk looks
- **Quiet productivity** — designed for people who value focus over noise

Whether someone is studying, working remotely, or building their dream desk, DESKOVIA helps them create a space that feels intentional and personal.

**Brand Promise:**  
Thoughtful design. Practical function. A workspace that feels like yours.

---

## Project Overview

This project is a Django-based frontend store for DESKOVIA. It includes a complete homepage experience, product listing, product detail pages, cart and checkout layouts, and an about section — all designed with a warm, minimal aesthetic.

The current version uses static product data (no database required), making it ideal for learning, demos, and early-stage development.

---

## Features

- Clean and modern homepage with hero section
- Category browsing (Stands, Desk Mats, Organizers, Lighting)
- Best Sellers auto-scrolling carousel
- Full product collection with **View More / View Less**
- Product detail pages
- Cart and checkout page layouts
- Responsive design for desktop, tablet, and mobile
- Smooth UI interactions and hover effects
- Brand story and testimonials section

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python     | Backend language |
| Django     | Web framework |
| HTML5      | Structure |
| CSS3       | Styling & responsive layout |
| JavaScript | Carousel, View More, UI interactions |
| Google Fonts | Playfair Display + Raleway |

---

## Project Structure
mysite/

├── manage.py

├── mysite/                 # Project settings

│   ├── settings.py

│   ├── urls.py

│   └── ...

└── store/                  # Main app

├── views.py            # Product data & page views

├── urls.py

├── templates/store/    # HTML templates

│   ├── base.html

│   ├── home.html

│   ├── products.html

│   ├── product_detail.html

│   └── includes/

└── static/store/       # CSS, JS, images

├── css/style.css

├── js/script.js

└── images/
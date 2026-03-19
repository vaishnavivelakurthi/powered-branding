from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        brand_name = request.form["brand_name"]
        industry = request.form["industry"]

        # Taglines
        slogans = [
            f"{brand_name} - Innovation for the future",
            f"{brand_name} - Powering the {industry} world",
            f"{brand_name} - Smart solutions for modern life",
            f"{brand_name} - Where ideas become reality"
        ]

        # Marketing captions
        promotions = [
            f"🚀 Discover the future with {brand_name}",
            f"✨ {brand_name} is redefining the {industry} industry",
            f"🔥 Upgrade your experience with {brand_name}",
            f"💡 Smart solutions powered by {brand_name}"
        ]

        # Social media posts
        social_posts = [    
            f"🚀 Introducing {brand_name}! Innovation starts today.",
            f"✨ Welcome to {brand_name}, where {industry} meets creativity.",
            f"🔥 {brand_name} is transforming the {industry} world.",
            f"💡 Discover smarter solutions with {brand_name}."
        ]

        # Hashtags
        hashtags = [
            f"#{brand_name} #{industry} #Startup",
            f"#{brand_name} #Business #Innovation",
            f"#{brand_name} #{industry} #Success",
            f"#{brand_name} #BrandLaunch"
        ]

        # -------- Industry Based Icon --------

        industry_lower = industry.lower()

        if "food" in industry_lower or "restaurant" in industry_lower:
            icon = "fa-solid fa-burger"

        elif "tech" in industry_lower or "software" in industry_lower:
            icon = "fa-solid fa-laptop"

        elif "fitness" in industry_lower or "gym" in industry_lower:
            icon = "fa-solid fa-dumbbell"

        elif "fashion" in industry_lower or "clothing" in industry_lower:
            icon = "fa-solid fa-shirt"

        elif "education" in industry_lower or "school" in industry_lower:
            icon = "fa-solid fa-graduation-cap"

        elif "finance" in industry_lower:
            icon = "fa-solid fa-chart-line"

        else:
            icon = "fa-solid fa-rocket"

        # -------- Assets Dictionary --------

        assets = {
            "icon": icon,
            "tagline": random.choice(slogans),
            "promotion": random.choice(promotions),
            "post": random.choice(social_posts),
            "hashtags": random.choice(hashtags)
        }

        return render_template("dashboard.html", brand=brand_name, assets=assets)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
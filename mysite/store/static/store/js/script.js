// DESKOVIA JavaScript


document.addEventListener("DOMContentLoaded", function () {

    // 1. Best Sellers Auto Carousel
    const productGrid = document.querySelector(".best-sellers-slider");
    const nextButton = document.querySelector(".slider-next");
    const prevButton = document.querySelector(".slider-prev");

    if (productGrid && nextButton && prevButton) {

        const scrollAmount = 280;

        nextButton.addEventListener("click", function () {
            productGrid.scrollBy({
                left: scrollAmount,
                behavior: "smooth"
            });
        });

        prevButton.addEventListener("click", function () {
            productGrid.scrollBy({
                left: -scrollAmount,
                behavior: "smooth"
            });
        });

        // Auto move carousel
        let autoScroll = setInterval(function () {
            if (productGrid.scrollLeft + productGrid.clientWidth >= productGrid.scrollWidth - 10) {
                productGrid.scrollTo({
                    left: 0,
                    behavior: "smooth"
                });
            } else {
                productGrid.scrollBy({
                    left: scrollAmount,
                    behavior: "smooth"
                });
            }
        }, 3000);

        // Pause on hover
        productGrid.addEventListener("mouseenter", function () {
            clearInterval(autoScroll);
        });

        productGrid.addEventListener("mouseleave", function () {
            autoScroll = setInterval(function () {
                if (productGrid.scrollLeft + productGrid.clientWidth >= productGrid.scrollWidth - 10) {
                    productGrid.scrollTo({
                        left: 0,
                        behavior: "smooth"
                    });
                } else {
                    productGrid.scrollBy({
                        left: scrollAmount,
                        behavior: "smooth"
                    });
                }
            }, 3000);
        });
    }


    // 2. Every Detail Matters - View More / View Less
    const viewMoreBtn = document.getElementById("viewMoreBtn");
    const allCollectionCards = document.querySelectorAll(".collection-card");
    const INITIAL_VISIBLE = 4;

    if (viewMoreBtn && allCollectionCards.length > INITIAL_VISIBLE) {
        let expanded = false;

        // Ensure only first 4 are visible on load
        allCollectionCards.forEach(function (card, index) {
            if (index >= INITIAL_VISIBLE) {
                card.classList.add("hidden-card");
            } else {
                card.classList.remove("hidden-card");
            }
        });

        viewMoreBtn.addEventListener("click", function () {
            expanded = !expanded;

            allCollectionCards.forEach(function (card, index) {
                if (index >= INITIAL_VISIBLE) {
                    if (expanded) {
                        card.classList.remove("hidden-card");
                    } else {
                        card.classList.add("hidden-card");
                    }
                }
            });

            viewMoreBtn.textContent = expanded ? "View Less" : "View More";

            if (!expanded) {
                const collectionSection = document.getElementById("collection");
                if (collectionSection) {
                    collectionSection.scrollIntoView({ behavior: "smooth", block: "start" });
                }
            }
        });
    }


    // 3. Statistics Counter Animation
    const counters = document.querySelectorAll(".story-stats h3");

    counters.forEach(function (counter) {

        const originalText = counter.textContent.trim();

        if (!originalText.includes("+")) {
            return;
        }

        const target = parseInt(originalText);

        if (isNaN(target)) {
            return;
        }

        let count = 0;

        const interval = setInterval(function () {

            count++;

            counter.textContent = count + "+";

            if (count >= target) {
                clearInterval(interval);
            }

        }, 100);

    });


    // 4. Add to Cart Button Feedback
    const cartButtons = document.querySelectorAll(".add-to-cart-btn");

    cartButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const originalText = button.textContent;
            button.textContent = "Added!";
            button.disabled = true;

            setTimeout(function () {
                button.textContent = originalText;
                button.disabled = false;
            }, 1500);

        });

    });

});

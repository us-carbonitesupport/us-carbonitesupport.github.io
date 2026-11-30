// =====================================
// CARBONITE HELP CENTER JAVASCRIPT
// =====================================


// LOGIN FORM DEMO

const loginForm = document.getElementById("loginForm");

if (loginForm) {

    loginForm.addEventListener("submit", function(event) {

        event.preventDefault();

        const message = document.getElementById("loginMessage");

        message.innerHTML = `
            <div class="alert alert-info">
                This is a demonstration login page.
                No account authentication is configured.
            </div>
        `;

    });

}


// SUPPORT FORM DEMO

const supportForm = document.getElementById("supportForm");

if (supportForm) {

    supportForm.addEventListener("submit", function(event) {

        event.preventDefault();

        const message = document.getElementById("supportMessage");

        message.innerHTML = `
            <div class="alert alert-success">
                This is a demo form. Your message has not
                been transmitted or saved.
            </div>
        `;

        supportForm.reset();

    });

}


// NAVBAR SCROLL EFFECT

window.addEventListener("scroll", function() {

    const navbar = document.querySelector(".navbar");

    if (navbar) {

        if (window.scrollY > 50) {

            navbar.classList.add("shadow");

        } else {

            navbar.classList.remove("shadow");

        }

    }

});


// CURRENT YEAR

const footerYear = document.querySelector(".footer-bottom p");

if (footerYear) {

    footerYear.innerHTML =
        footerYear.innerHTML.replace("2026", new Date().getFullYear());

}

function setupReviewSlider() {
    const track = document.getElementById("reviewTrack");
    const container = track?.parentElement;

    if (!track || !container) return;

    function updateSlider() {
        const distance = track.scrollWidth - container.clientWidth;

        track.style.setProperty(
            "--review-distance",
            `${-Math.max(0, distance)}px`
        );

        track.classList.remove("animate-reviews");

        void track.offsetWidth;

        if (distance > 0) {
            track.classList.add("animate-reviews");
        }
    }

    updateSlider();

    window.addEventListener("resize", updateSlider);

    track.querySelectorAll("img").forEach(img => {
        img.addEventListener("load", updateSlider);
    });
}

document.addEventListener("DOMContentLoaded", setupReviewSlider);
document.addEventListener("DOMContentLoaded", function () {

    const track = document.getElementById("reviewTrack");
    const slider = document.querySelector(".review-marquee");

    if (!track || !slider) return;

    // Hover to pause
    slider.addEventListener("mouseenter", function () {
        track.classList.add("paused");
    });

    // Resume after leaving
    slider.addEventListener("mouseleave", function () {
        track.classList.remove("paused");
    });

    // Click to pause or resume
    slider.addEventListener("click", function () {
        track.classList.toggle("paused");
    });

});
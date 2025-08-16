let currentIndex = 0;

function updateSlider() {
    const slides = document.querySelectorAll(".slide");
    const thumbnails = document.querySelectorAll(".thumbnails img");

    document.getElementById("slider").style.transform = `translateX(-${currentIndex * 100}%)`;

    thumbnails.forEach((thumb, i) => {
        thumb.classList.toggle("active", i === currentIndex);
    });
}

function moveSlide(step) {
    const slides = document.querySelectorAll(".slide");
    currentIndex = (currentIndex + step + slides.length) % slides.length;
    updateSlider();
}

function goToSlide(index) {
    currentIndex = index;
    updateSlider();
}

// Inizializza la prima miniatura attiva
document.addEventListener("DOMContentLoaded", updateSlider);

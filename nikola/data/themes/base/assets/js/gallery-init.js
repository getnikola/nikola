(function () {
    var galleryData = document.getElementById('gallery-data');
    if (!galleryData) {
        return;
    }
    var jsonContent = JSON.parse(galleryData.textContent);
    var thumbnailSize = parseInt(galleryData.dataset.thumbnailSize, 10);
    renderGallery(jsonContent, thumbnailSize);
    window.addEventListener('resize', function () {
        renderGallery(jsonContent, thumbnailSize);
    });
})();

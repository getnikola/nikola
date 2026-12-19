baguetteBox.run('#content', {
    ignoreClass: 'islink',
    captions: function (element) {
        var i = element.getElementsByTagName('img')[0];
        return i === undefined ? '' : i.alt;
    }
});

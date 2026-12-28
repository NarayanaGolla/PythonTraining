document.addEventListener("DOMContentLoaded", function(event) {
    console.log('Hello');
    let sc = document.createElement('script');
    sc.setAttribute('src', 'https://cdn.tiny.cloud/1/9nuxufayrl5u9iuojb8qg3y51hd442rp9q06ufxxs8sv0qc6/tinymce/7/tinymce.min.js');
    document.head.appendChild(sc);
    sc.onload = () => {
        tinymce.init({
            selector: '#id_content',
            apiKey: '9nuxufayrl5u9iuojb8qg3y51hd442rp9q06ufxxs8sv0qc6',  // Add your API key here
        });
    }
});
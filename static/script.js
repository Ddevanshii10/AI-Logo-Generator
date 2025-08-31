document.getElementById('logoForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    const form = e.target;
    const spinner = document.getElementById('spinner');
    const gallery = document.getElementById('gallery');
    const errorDiv = document.getElementById('error');
    spinner.style.display = 'block';
    gallery.innerHTML = '';
    errorDiv.textContent = '';
    const formData = new FormData(form);
    try {
        const res = await fetch('/generate', {
            method: 'POST',
            body: formData
        });
        const data = await res.json();
        spinner.style.display = 'none';
        
        if (data.error) {
            errorDiv.textContent = data.error;
            return;
        }
        
        if (data.images && data.images.length > 0) {
            data.images.forEach(url => {
                const div = document.createElement('div');
                div.className = 'logo-item';
                const img = document.createElement('img');
                img.src = url;
                img.alt = 'Generated Logo';
                const a = document.createElement('a');
                a.href = url;
                a.download = 'logo.png';
                a.textContent = 'Download';
                div.appendChild(img);
                div.appendChild(a);
                gallery.appendChild(div);
            });
        } else {
            errorDiv.textContent = 'No logos generated.';
        }
    } catch (err) {
        spinner.style.display = 'none';
        errorDiv.textContent = 'Error generating logos.';
    }
});

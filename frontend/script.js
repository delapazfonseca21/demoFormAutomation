document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('evaluationForm');
    const modal = document.getElementById('resultModal');
    const loadingOverlay = document.getElementById('loadingOverlay');
    const closeModalBtn = document.getElementById('closeModal');

    const API_URL = 'http://localhost:5000/evaluar';

    form.addEventListener('submit', async function (e) {
        e.preventDefault();

        // Validate contact fields
        const nombre = document.getElementById('nombre').value.trim();
        const celular = document.getElementById('celular').value.trim();
        const correo = document.getElementById('correo').value.trim();

        if (!nombre || !celular || !correo) {
            alert('Por favor, complete todos los campos de contacto.');
            return;
        }

        // Validate all questions answered
        const totalQuestions = 10;
        let unanswered = 0;

        for (let i = 1; i <= totalQuestions; i++) {
            const selected = document.querySelector(`input[name="q${i}"]:checked`);
            if (!selected) unanswered++;
        }

        if (unanswered > 0) {
            alert(`Faltan ${unanswered} pregunta(s) por responder.`);
            return;
        }

        // Calculate score
        let score = 0;
        for (let i = 1; i <= totalQuestions; i++) {
            const selected = document.querySelector(`input[name="q${i}"]:checked`);
            if (selected) {
                score += parseInt(selected.value);
            }
        }

        // Show loading
        loadingOverlay.classList.remove('hidden');

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    nombre: nombre,
                    celular: celular,
                    correo: correo,
                    puntaje: score
                })
            });

            const data = await response.json();

            loadingOverlay.classList.add('hidden');

            if (data.success) {
                showResult(score, data.recomendacion);
                form.reset();
            } else {
                alert('Error al procesar: ' + (data.message || 'Error desconocido'));
            }
        } catch (error) {
            loadingOverlay.classList.add('hidden');
            alert('Error de conexión con el servidor. Asegúrese de que el backend esté ejecutándose.');
            console.error('Error:', error);
        }
    });

    function showResult(score, recomendacion) {
        const resultIcon = document.getElementById('resultIcon');
        const resultTitle = document.getElementById('resultTitle');
        const resultMessage = document.getElementById('resultMessage');
        const resultScore = document.getElementById('resultScore');

        let icon, title, message, color;

        if (score >= 6) {
            icon = '🔴';
            title = 'Asesoría Necesaria';
            message = 'Su caso requiere asesoría especializada. Le recomendamos agendar una consulta con nuestro bufete para recibir orientación legal personalizada.';
            color = '#c53030';
        } else if (score >= 4) {
            icon = '🟡';
            title = 'Se Recomienda Vigilancia';
            message = 'Su caso presenta áreas de mejora. Le recomendamos estar pendiente de nuestro boletín jurídico para mantenerse informado sobre cambios relevantes.';
            color = '#d69e2e';
        } else {
            icon = '🟢';
            title = 'No es Necesaria la Asesoría';
            message = 'Su situación actual no requiere asesoría legal inmediata. Continúe con sus buenas prácticas empresariales.';
            color = '#38a169';
        }

        resultIcon.textContent = icon;
        resultTitle.textContent = title;
        resultTitle.style.color = color;
        resultMessage.textContent = message;
        resultScore.textContent = `Puntaje obtenido: ${score} de 10`;

        modal.classList.remove('hidden');
    }

    closeModalBtn.addEventListener('click', function () {
        modal.classList.add('hidden');
    });

    modal.addEventListener('click', function (e) {
        if (e.target === modal) {
            modal.classList.add('hidden');
        }
    });
});

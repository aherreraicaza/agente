const express = require('express');
const app = express();

// Verificar si el usuario esta suscrito
app.get('/verificar-suscripcion', (req, res) => {
    // Código para verificar la suscripcion del usuario
});

// Obtener la licencia del usuario
app.get('/obtener-licencia', (req, res) => {
    // Código para obtener la licencia del usuario
});

// Suscribirse al sistema
app.post('/suscribirse', (req, res) => {
    // Código para suscribir al usuario
});

============================================================
3) ACCIONES
============================================================
ACTIONS:
- ACTION: VERIFICAR_SUSCRIPCION(verificar_suscrito)
- ACTION: OBTENER_LICENCIA(obtener_licencia)
- ACTION: SUSCRIBIRSE(suscribirse)
- ACTION: USAR_IA_CODIGO(Check si la licencia es vigente)
============================================================
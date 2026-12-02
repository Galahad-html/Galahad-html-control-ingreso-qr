const express = require('express');
const apiController = require('../controllers/api.controller');
const { requiereApiKey } = require('../middlewares/auth');

const router = express.Router();

router.post('/asistencias/registro', requiereApiKey, apiController.registrarAsistencia);

module.exports = router;
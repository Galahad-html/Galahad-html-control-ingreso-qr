const puertaModel = require('../models/puerta.model');
const registroService = require('../services/registro.service');

async function registrarAsistencia(req, res) {
  const { codigo_qr: codigoQr, puerta_id: puertaId } = req.body || {};

  if (typeof codigoQr !== 'string' || !codigoQr || !Number.isInteger(puertaId)) {
    return res.status(400).json({ error: 'Datos incompletos' });
  }

  try {
    if (!(await puertaModel.existe(puertaId))) {
      return res.status(400).json({ error: 'Puerta inexistente' });
    }
    const resultado = await registroService.registrarPorQr(codigoQr, puertaId);
    res.json(resultado);
  } catch (error) {
    console.error(error);
    res.status(500).json({ error: 'Error interno' });
  }
}

module.exports = { registrarAsistencia };
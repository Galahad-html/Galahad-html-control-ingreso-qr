const configModel = require('../models/config.model');

const CLAVE_TOLERANCIA = 'tolerancia_minutos';
const TOLERANCIA_MAXIMA = 120;

async function mostrar(req, res) {
  const tolerancia = await configModel.obtenerNumero(CLAVE_TOLERANCIA, 5);
  res.render('configuracion', {
    titulo: 'Configuración',
    tolerancia,
    guardado: req.query.guardado === '1',
    error: null,
  });
}

async function guardar(req, res) {
  const tolerancia = Number(req.body.tolerancia);

  if (!Number.isInteger(tolerancia) || tolerancia < 0 || tolerancia > TOLERANCIA_MAXIMA) {
    return res.status(400).render('configuracion', {
      titulo: 'Configuración',
      tolerancia: req.body.tolerancia,
      guardado: false,
      error: `La tolerancia debe ser un número entero entre 0 y ${TOLERANCIA_MAXIMA}`,
    });
  }

  await configModel.guardar(CLAVE_TOLERANCIA, tolerancia);
  res.redirect('/configuracion?guardado=1');
}

module.exports = { mostrar, guardar };
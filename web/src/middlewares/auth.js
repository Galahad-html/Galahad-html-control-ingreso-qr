const crypto = require('crypto');

function requiereLogin(req, res, next) {
  if (!req.session.usuario) {
    return res.redirect('/login');
  }
  next();
}

function requiereRol(...rolesPermitidos) {
  return (req, res, next) => {
    if (!rolesPermitidos.includes(req.session.usuario.rol)) {
      return res.status(403).send('No tienes permiso para ver esta página');
    }
    next();
  };
}

/** Protege la API de las puertas con una clave en la cabecera x-api-key. */
function requiereApiKey(req, res, next) {
  const esperada = Buffer.from(process.env.PUERTAS_API_KEY || '');
  const recibida = Buffer.from(req.get('x-api-key') || '');

  const valida =
    esperada.length > 0 &&
    esperada.length === recibida.length &&
    crypto.timingSafeEqual(esperada, recibida);

  if (!valida) return res.status(401).json({ error: 'API key invalida' });
  next();
}

module.exports = { requiereLogin, requiereRol, requiereApiKey };
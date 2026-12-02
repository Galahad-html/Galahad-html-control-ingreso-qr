const db = require('../config/db');

async function existe(id) {
  const [filas] = await db.query('SELECT id FROM puertas WHERE id = ?', [id]);
  return filas.length > 0;
}

module.exports = { existe };
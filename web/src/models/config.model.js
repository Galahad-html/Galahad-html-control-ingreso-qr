const db = require('../config/db');

async function obtenerNumero(clave, valorPorDefecto) {
  const [filas] = await db.query('SELECT valor FROM configuracion WHERE clave = ?', [clave]);
  return filas[0] ? Number(filas[0].valor) : valorPorDefecto;
}

async function guardar(clave, valor) {
  await db.query(
    `INSERT INTO configuracion (clave, valor) VALUES (?, ?)
     ON DUPLICATE KEY UPDATE valor = VALUES(valor)`,
    [clave, String(valor)]
  );
}

module.exports = { obtenerNumero, guardar };
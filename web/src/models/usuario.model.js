const bcrypt = require('bcryptjs');
const db = require('../config/db');

const ADMIN_POR_DEFECTO = {
  nombre: 'Administrador',
  email: 'admin@empresa.com',
  password: 'Admin123!',
  rol: 'admin',
};

async function buscarPorEmail(email) {
  const [filas] = await db.query(
    'SELECT id, nombre, email, password_hash, rol FROM usuarios WHERE email = ? AND activo = 1',
    [email]
  );
  return filas[0] || null;
}

/**
 * Crea el usuario administrador por defecto si aún no existe en la BD.
 * Usa INSERT IGNORE para ser seguro ante arranques simultáneos y no sobrescribir
 * la contraseña si el usuario ya existía.
 */
async function asegurarAdminPorDefecto() {
  const [existente] = await db.query(
    'SELECT id FROM usuarios WHERE email = ?',
    [ADMIN_POR_DEFECTO.email]
  );
  if (existente.length > 0) return;

  const hash = await bcrypt.hash(ADMIN_POR_DEFECTO.password, 10);
  await db.query(
    `INSERT IGNORE INTO usuarios (nombre, email, password_hash, rol)
     VALUES (?, ?, ?, ?)`,
    [ADMIN_POR_DEFECTO.nombre, ADMIN_POR_DEFECTO.email, hash, ADMIN_POR_DEFECTO.rol]
  );
}

module.exports = { buscarPorEmail, asegurarAdminPorDefecto };
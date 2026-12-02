const trabajadorModel = require('../models/trabajador.model');
const asistenciaModel = require('../models/asistencia.model');
const configModel = require('../models/config.model');

const TOLERANCIA_POR_DEFECTO = 5;

/** Valida el QR y registra la entrada. Devuelve un objeto con el campo `estado`. */
async function registrarPorQr(codigoQr, puertaId) {
  const trabajador = await trabajadorModel.buscarPorQr(codigoQr);
  if (!trabajador) return { estado: 'invalido' };

  const nombre = `${trabajador.nombres} ${trabajador.apellidos}`;
  const tolerancia = await configModel.obtenerNumero('tolerancia_minutos', TOLERANCIA_POR_DEFECTO);
  const asistencia = await asistenciaModel.registrarEntrada(trabajador.id, puertaId, tolerancia);

  if (!asistencia) return { estado: 'duplicado', nombre };

  return {
    estado: 'registrado',
    nombre,
    hora_entrada: asistencia.hora_entrada,
    minutos_tardanza: asistencia.minutos_tardanza,
  };
}

module.exports = { registrarPorQr };
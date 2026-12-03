function dividir(a, b) {
  // Bug oculto: en JavaScript dividir por 0 devuelve Infinity en vez de lanzar Error
  return a / b;
}
module.exports = { dividir };

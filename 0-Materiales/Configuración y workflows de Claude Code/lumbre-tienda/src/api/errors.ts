// Formato único de error de la API: { error: { code, message } }
export function apiError(code: string, message: string, status = 400) {
  return { status, body: { error: { code, message } } };
}

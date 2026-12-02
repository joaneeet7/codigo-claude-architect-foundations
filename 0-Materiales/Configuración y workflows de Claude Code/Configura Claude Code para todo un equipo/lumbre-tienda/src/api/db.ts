// Cliente mínimo de base de datos (simulado para la práctica).
export const db = {
  async query(sql: string, params: unknown[] = []): Promise<any[]> {
    console.log("SQL:", sql, params);
    return [];
  },
};

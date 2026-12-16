public class RecursoReporte implements AutoCloseable {
    private final String nombreArchivo;
    private boolean cerrado = false;

    public RecursoReporte(String nombreArchivo) {
        this.nombreArchivo = nombreArchivo;
        System.out.println("  [RecursoReporte] Abriendo: " + nombreArchivo);
    }

    public String generarResumen(boolean simularFallo) {
        if (simularFallo) {
            throw new IllegalStateException("Error leyendo " + nombreArchivo);
        }
        return "Resumen OK de " + nombreArchivo;
    }

    public boolean isCerrado() {
        return cerrado;
    }

    @Override
    public void close() {
        cerrado = true;
        System.out.println("  [RecursoReporte] Cerrado automaticamente: " + nombreArchivo);
    }
}

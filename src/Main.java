public class Main {
    public static void main(String[] args) {
        ConversorSeguro conversor = new ConversorSeguro();
        System.out.println("Parseo '25': " + conversor.parsearEnteroSeguro("25", -1));
        System.out.println("Parseo 'abc': " + conversor.parsearEnteroSeguro("abc", -1));

        CalculadoraSegura calc = new CalculadoraSegura();
        System.out.println(calc.dividirConRegistro(10, 4));
        System.out.println(calc.dividirConRegistro(10, 0));

        ValidadorEdad validador = new ValidadorEdad();
        try {
            System.out.println(validador.validar(20));
            System.out.println(validador.validar(-5));
        } catch (IllegalArgumentException e) {
            System.out.println("Excepcion capturada: " + e.getMessage());
        }

        LectorReporteSeguro lector = new LectorReporteSeguro();
        System.out.println(lector.leerResumen("notas_u3.txt", false));
        System.out.println(lector.leerResumen("corrupto.txt", true));
    }
}

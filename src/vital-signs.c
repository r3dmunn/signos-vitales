
float calcular_imc(float peso, float altura){
    float imc = peso/(altura*altura);
    return imc;
}

int frecuencia_maxima(int edad){
    return 220-edad;
}

char *clasificar_imc(float imc){
    if (imc < 18.5){
        return "Bajo peso";
    } else if (imc <25) {
        return "Peso normal";
    } else if (imc<30){
        return "Sobrepeso";
    } else {
        return "Obesidad";
    }
}


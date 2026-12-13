//Made with TTM(Type-To-Make) language :D
#include <stdio.h>
int main()
{

	float x;
	float y;
	float resultado;
	printf("Digite o primeiro numero: ");
	scanf("%f", &x);
	printf("\n Digite o segundo numero: ");
	scanf("%f", &y);
	resultado = x + y;
	printf("\nSoma: ");
	printf("%f", resultado);
	resultado = x - y;
	printf("\nSubtracao: ");
	printf("%f", resultado);
	resultado = x * y;
	printf("\nMultiplicacao: ");
	printf("%f", resultado);
	resultado = x / y;
	printf("\nDivisao: ");
	printf("%f", resultado);
	return 0;
}
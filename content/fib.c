# include <stdio.h>

// fibbonacci
int main() {
	int n, a = 0, b = 1;
	printf("Enter n : ");
	
	scanf("%d", &n);
	
	for(int i = 0; i < n; i++)
	{
		printf("%d ", a);
		int t = a + b;
		a = b;
		b = t;
	}

	return 0;
}
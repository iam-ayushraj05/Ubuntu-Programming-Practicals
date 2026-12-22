#include <stdio.h>
#include <string.h>

int main() 
{    
       //char name[] = "Ayush";
       char name[20];
       printf("enter name");
       scanf("%s" , name);
	printf("%s\n" , name);
	
	printf("%c" , name[2]);
	
	int len = strlen(name);
	printf("length = %d" , len);
	
	return 0;
}

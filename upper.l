%option noyywrap
%{
#include <stdio.h>
int upper_tokens = 0, lower_tokens = 0;
%}

%%
[A-Z][a-z]+ { upper_tokens++; lower_tokens++; }
[A-Z]+      upper_tokens++;
[a-z]+      lower_tokens++;
\n {
    printf("\nTokens with uppercase letters: %d\n", upper_tokens);
    printf("Tokens with lowercase letters: %d\n", lower_tokens);
}
[ \t] ;
. ;
%%

int main()
{
    printf("Enter string:\n");
    yylex();
    return 0;
}

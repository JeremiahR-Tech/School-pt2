/*
    Jeremiah Richard
    12/6/2023
    Assignment5-6
    Problem 4

    This program is suppose to use back substitution 
    to introduce matrix dot product
*/
double random(int lower, int upper) 
{  
        double num = (rand() % 
        (upper - lower + 1)) + lower;

        return num;
} 

#define MATRIX_SIZE 128

#include <stdio.h>
#include <stdlib.h>
#include "mpi.h"

int main(argc,argv)
int argc;
char *argv[];
{
    int myid = 0, size;

    // This is a diagnal matrix size
    double X[MATRIX_SIZE] = { 0 };
    double A[MATRIX_SIZE][MATRIX_SIZE] = { 0 };
    double B[MATRIX_SIZE] = { 0 };

    // Intializing X array
    for(int i = 0; i < MATRIX_SIZE;i++)
    {
        X[i] = i+1;
    }

    // Intializing the A matrix
    for(int i = 0; i < MATRIX_SIZE;i++)
    {
        for(int j = 0; j < MATRIX_SIZE;j++)
        {
            A[i][j] = random(-1024,1024);
        }
    }

    MPI_Init(&argc,&argv);
    MPI_Comm_rank(MPI_COMM_WORLD,&myid);
    MPI_Comm_size(MPI_COMM_WORLD, &size);


    for(int i = MATRIX_SIZE-1; i >= 0; i--)
    {
        B[i] = X[i] * A[i][i];
        if(i <= myid)
        {
            for(int k = myid; k > i-1; k--)
            {
                B[k] = B[k] - (X[i] * A[k][i]);
            }
        }
    }

    MPI_Finalize();


    return 0;
}
# Makefile - Calculadora de Signos Vitales
# Uso:
#   make        -> compila la biblioteca libcalc.so
#   make run    -> compila (si hace falta) y abre la interfaz
#   make clean  -> borra lo generado

CC      = gcc
CFLAGS  = -Wall -Wextra -shared -fPIC
LIB     = libcalc.so
SRC     = vital-signs.c

all: $(LIB)

$(LIB): $(SRC)
	$(CC) $(CFLAGS) -o $@ $<

run: $(LIB)
	python3 app.py

clean:
	rm -f $(LIB)

.PHONY: all run clean

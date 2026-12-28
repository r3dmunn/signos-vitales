# Makefile - Calculadora de Signos Vitales
# Uso:
#   make        -> compila la biblioteca libcalc.so
#   make run    -> compila (si hace falta) y abre la interfaz
#   make clean  -> borra lo generado

CC      = gcc
CFLAGS  = -Wall -Wextra -shared -fPIC
LIB     = libcalc.so
SRC     = src/vital-signs.c
OBJDIR = gui

all: $(LIB)

$(LIB): $(SRC)
	$(CC) $(CFLAGS) -o $(OBJDIR)/$@ $<

run: $(LIB)
	python3 gui/app.py

clean:
	rm -f $(LIB)

.PHONY: all run clean

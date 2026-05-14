class Libro:
    def __init__(self, titulo, autor, isbn, disponible, prestamos):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = disponible
        self.prestamos = prestamos

    def __str__(self):
        return f"libros: {self.titulo} por {self.autor}; disponible: {self.disponible}"
    
    def prestar(self):
        if self.disponible:
            self.disponible = False
        return f"{self.titulo} prestado con éxito"

    def devolver(self):
        self.disponible = True
        return f"{self.titulo} devuelto y disponible nuevamente"
            
libro_uno = Libro("Cien años de soledad", "Gabo", "140526", True)
libro_dos = Libro("El principito", "Saint-Exúpery", "260513", True)

print(libro_uno.prestar())
print(libro_uno.devolver())

catalogo = [libro_uno, libro_dos]

for libro in catalogo:
    print(libro)


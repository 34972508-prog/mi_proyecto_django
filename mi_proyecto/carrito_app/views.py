# carrito_app/views.py
from django.shortcuts import render, redirect, get_object_or_404

# Datos mokeados para los productos
productos = [
    {'id': 1, 'nombre': 'Laptop', 'precio': 1200},
    {'id': 2, 'nombre': 'Mouse', 'precio': 25},
    {'id': 3, 'nombre': 'Teclado', 'precio': 75},
    {'id': 4, 'nombre': 'Monitor', 'precio': 300},
]

def lista_productos(request):
    """Muestra la lista de productos."""
    return render(request, 'productos.html', {'productos': productos})

def agregar_al_carrito(request, producto_id):
    """Agrega un producto al carrito (usando sesiones)."""
    carrito = request.session.get('carrito', [])
    carrito.append(producto_id)
    request.session['carrito'] = carrito
    return redirect('ver_carrito')

def ver_carrito(request):
    """Muestra los productos en el carrito."""
    carrito_ids = request.session.get('carrito', [])
    items_carrito = [p for p in productos if p['id'] in carrito_ids]
    total = sum(item['precio'] for item in items_carrito)
    
    return render(request, 'carrito.html', {
        'items_carrito': items_carrito,
        'total': total
    })

def eliminar_del_carrito(request, producto_id):
    """Elimina una instancia de producto del carrito."""
    carrito = request.session.get('carrito', [])
    try:
        carrito.remove(producto_id)
    except ValueError:
        pass
    request.session['carrito'] = carrito
    return redirect('ver_carrito')
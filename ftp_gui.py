import os
from ftplib import FTP
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, scrolledtext

SERVIDOR_IP = "11.11.1.214"
USUARIO = "ftpuser"
CONTRASENA = "123"

ESCRITORIO = os.path.join(os.path.expanduser("~"), "Desktop")


def conectar_ftp():
	try:
		ftp = FTP(SERVIDOR_IP)
		ftp.login(user=USUARIO, passwd=CONTRASENA)
		ftp.set_pasv(True)
		return ftp
	except Exception as e:
		messagebox.showerror("Error", f"No se pudo conectar\n{e}")
		return None


def listar_archivos():
	area.delete(1.0, tk.END)

	ftp = conectar_ftp()

	if ftp:
		try:
			lineas = []

			def guardar(texto):
				lineas.append(texto)

			ftp.retrlines("LIST", guardar)

			for linea in lineas:
				area.insert(tk.END, linea + "\n")

			ftp.quit()

		except Exception as e:
			messagebox.showerror("Error", str(e))


def descargar_archivo():
	nombre = simpledialog.askstring(
		"Descargar",
		"Ingrese nombre del archivo:"
	)

	if not nombre:
		return

	ruta = os.path.join(ESCRITORIO, nombre)

	ftp = conectar_ftp()

	if ftp:
		try:
			with open(ruta, "wb") as archivo:
				ftp.retrbinary(
					f"RETR {nombre}",
					archivo.write
				)

			ftp.quit()

			messagebox.showinfo(
				"Exito",
				f"Guardado en:\n{ruta}"
			)

		except Exception as e:
			messagebox.showerror(
				"Error",
				str(e)
			)


def subir_archivo():
	ruta = filedialog.askopenfilename(
		initialdir=ESCRITORIO
	)

	if not ruta:
		return

	nombre = os.path.basename(ruta)

	ftp = conectar_ftp()

	if ftp:
		try:
			with open(ruta, "rb") as archivo:
				ftp.storbinary(
					f"STOR {nombre}",
					archivo
				)

			ftp.quit()

			messagebox.showinfo(
				"Exito",
				"Archivo subido correctamente"
			)

		except Exception as e:
			messagebox.showerror(
				"Error",
				str(e)
			)


ventana = tk.Tk()
ventana.title("Cliente FTP GUI")
ventana.geometry("700x450")

titulo = tk.Label(
	ventana,
	text="CLIENTE FTP",
	font=("Arial", 18)
)

titulo.pack(pady=10)

frame = tk.Frame(ventana)
frame.pack()

btn1 = tk.Button(
	frame,
	text="Enlistar Archivos",
	command=listar_archivos,
	width=20
)

btn2 = tk.Button(
	frame,
	text="Descargar Archivo",
	command=descargar_archivo,
	width=20
)

btn3 = tk.Button(
	frame,
	text="Subir Archivo",
	command=subir_archivo,
	width=20
)

btn1.grid(row=0, column=0, padx=10)
btn2.grid(row=0, column=1, padx=10)
btn3.grid(row=0, column=2, padx=10)

area = scrolledtext.ScrolledText(
	ventana,
	width=85,
	height=20
)

area.pack(pady=20)

ventana.mainloop()
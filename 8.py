asistencia=
int(input"porcentaje de asistencia:")
nota=int(input("nota final (0-20):"))

       if asistencia>=80:
   	if nota>=19:
	    	print(f"estatus:sobresaliente")
		elif nota>=14:
			print(f"aprobado")
		elif nota>=10:
			print(f"en recuperacion")
		else:
				print(f"reprobado")
		
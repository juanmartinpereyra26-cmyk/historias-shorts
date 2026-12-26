import sys;W=int(sys.argv[1]);sys.argv=['x','[]','2']
import torch,soundfile as sf,time
exec(open('gen.py').read().split("if __name__")[0])
L=dict(hook='¡Imagina despertar dentro de un ataúd! Enterrado... ¡vivo!',
miedo='En el siglo diecinueve, ¡millones de personas le tenían pánico a eso!',
medicos='Porque los médicos, a veces, ¡confundían a un desmayado con un muerto!',
wash='Hasta George Washington pidió que esperaran días... ¡antes de meterlo en su tumba!',
invento='Así que en mil ochocientos veintinueve, un médico alemán inventó... ¡el ataúd con alarma!',
cuerdas='Ataba cuerdas a las manos, los pies y la cabeza del muerto. Si algo se movía, ¡sonaba una campana!',
guardia='Entonces el vigilante corría, ¡y le bombeaba aire por un tubo!',
problema='Pero había un problema espantoso... ¡Los muertos también se mueven!',
gases='Al descomponerse, el cuerpo se hincha, tira de la cuerda, ¡y la campana suena sola!',
nadie='¿Y a cuántas personas salvó? Que se sepa... ¡a ninguna!',
fin='Así que si una noche escuchas una campana en el cementerio... ¡no caves!')
if __name__=='__main__':
    print('cargando',flush=True);m=load();m.prepare_conditionals('../papa/m_2_grave_misterio.wav',exaggeration=.8);print('listo',flush=True)
    for i,(k,n) in enumerate([(k,n) for n in (0,1) for k in L]):
        if i%2!=W:continue
        torch.manual_seed(10+n);t=time.time();a=m.generate(L[k],'es',exaggeration=(.8,1.05)[n],cfg_weight=(.4,.35)[n])[0].numpy()
        sf.write(f'c/{k}_{n}.wav',a,m.sr);print('OK',k,n,round(len(a)/m.sr,1),round(time.time()-t),flush=True)

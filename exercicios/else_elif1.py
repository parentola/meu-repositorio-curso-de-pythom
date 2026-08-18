nota = int(input('qual foi sua nota?'))

if nota >= 9:
    print ('super top')
elif nota >= 7:
    print('top')
elif nota >= 5:
    print ('mediotop')
else:
    print ('bot')

valor_compra = 90
programa_fidelidade = False

if valor_compra >= 100 and programa_fidelidade:
    print('vc tem direito ao frete gratis')
else:
    print('vc não tem direito ao frete gratis')


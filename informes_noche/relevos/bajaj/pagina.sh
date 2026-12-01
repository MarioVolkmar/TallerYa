#!/bin/sh
# uso: pagina.sh <lamina> "<titulo>" "<descripcion>"
M=/c/dev/TallerYa/informes_noche/piloto-esquema/motor
sed -e "s#datos/nmax-fig12-arte.js#datos/$1-arte.js#; s#datos/nmax-fig12.json#datos/$1.json#; s#<title>[^<]*</title>#<title>$2</title>#; 7s#content=\"[^\"]*\"#content=\"$3\"#" $M/cvt.html > $M/$1.html
grep -c "$1" $M/$1.html

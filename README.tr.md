# Tropical Luxury Villa

[English / All languages](README.md)

ap2332 ile OpenAI Codex’in Blender’da hazırladığı prosedürel mimari projesi. Yapay zekâ ile üretilmiş kod, modeller ve görselleştirmeler içerir.

![Havuz ve villa](renders/Swimming_Pool.png)

[Blender projesini indir](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [15 saniyelik kamera hareketini izle veya indir](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Altı görselleştirme](renders/)

## Sahneyi görüntüleme

Projeyi Blender 5.3.1’de aç. Sahnede iki katlı villa, üç yatak odası, açık plan oturma ve yemek alanı, sonsuzluk havuzu ve tropikal bahçe var. Prosedürel malzemeler kullanıldığından harici varlık indirmek gerekmez.

- 1–360. kareler, altın saatte 24 fps hızında villanın çevresinde bir kamera turu gösterir. Kamera görünümü için sayısal tuş takımında 0’a, oynatmak için Boşluk tuşuna bas.
- Gece aydınlatmasını önizlemek için 400. kareye git. Bu kare video aralığı dışındadır.
- “09 | Photography” koleksiyonundan başka bir kamera seç ve kadrajı değiştirmek için Ctrl + sayısal tuş takımında 0’a bas.

## Yeniden oluşturma

Betiği ayrı ve boş bir klasöre koy ve aşağıdaki komutu orada çalıştır. Betik aynı adlı dosyaların üzerine yazar; değiştirdiğin sürümleri önce yedekle.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Altı adet 1920 × 1080 PNG de dışa aktarmak için sondaki `-- build` ifadesini kaldır. Betik kamera anahtar karelerini oluşturur; video Cycles ile kare kare işlenir ve H.264 olarak kodlanır. Yayımlanan video 12 örnek ve OptiX gürültü giderme kullanır; projenin varsayılanı 96 örnektir.

## Lisans

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)

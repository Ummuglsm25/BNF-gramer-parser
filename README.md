# BNF Gramer Parser

BNF formatında yazılmış bir gramer dosyasını okuyup cümleleri ayrıştıran, parse tree çizen ve JSON çıktısı üreten Python uygulaması.

## Özellikler
- BNF gramer dosyasını okuma (`<sembol> ::= ... | ...`)
- Özyinelemeli ayrıştırma (recursive descent) ve geri izleme (backtracking)
- Geçerli cümleler için Graphviz ile parse tree görseli (PNG)
- Parse tree'yi JSON'a dönüştürme
- Geçersiz cümlelerde hatanın yeri, beklenen sembol ve nedenini açıklayan hata mesajı


## Kullanım
`grammar.txt` ve `sentences.txt` dosyalarını hazırla, sonra:
```bash
python main.py
```

## Örnek Gramer
```
<sentence> ::= <noun-phrase> <verb-phrase>
<noun-phrase> ::= <determiner> <noun>
<verb-phrase> ::= <verb> | <verb> <noun-phrase>
<determiner> ::= the | a
<noun> ::= cat | dog | man | telescope
<verb> ::= saw | liked | admired
```

## Örnek Çıktı
<img width="920" height="642" alt="1797715778901_image" src="https://github.com/user-attachments/assets/cbe391f2-3dc0-40d0-b7eb-8646294644d9" />



## Proje Hakkında
Üniversite dersi kapsamında 2 kişilik ekip projesi olarak geliştirildi.
Ekip arkadaşı: Sena Nur Mutlu

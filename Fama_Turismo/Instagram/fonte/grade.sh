cd "$(dirname "$0")/build/nove"; montage 9_*.png 8_*.png 7_*.png 6_*.png 5_*.png 4_*__01.png 3_*__01.png 2_*.png 1_*.png -tile 3x3 -geometry 620x775+5+5 grade.jpg
montage 4_*__0[2-7].png 3_*__0[2-6].png -tile 6x2 -geometry 410x513+5+5 slides.jpg

# İki Kaplumbağa Launch Dosyası

İki turtlesim penceresi kt1 ve kt2 isim alanlarında açılır. Her kaplumbağa kendi daire_param düğümünden farklı hız alır.

Dönüş hızları `config/iki_kaplumbaga.yaml` dosyasından okunur. İleri hızları `hiz1` ve `hiz2` argümanlarıyla değiştirilebilir.

## Derleme

Paketi çalışma alanının src klasörüne koyduktan sonra:

```bash
cd ~/ros2_hoca_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

Hızları komuttan değiştirmek için:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.5 hiz2:=2.5
```

Kaplumbağalar çalışırken başka bir terminalde bağlantıları görmek için:

```bash
source /opt/ros/humble/setup.bash
rqt_graph
```

Grafikte topic isimlerini de görmek için açılır menüden `Nodes/Topics (all)` seçilir. Programı durdurmak için launch terminalinde Ctrl+C kullanılır.

## Kaplumbağalar

İki kaplumbağanın farklı hızlarla hareket ederken görünümü:

![İki kaplumbağa](kaplumbagalar.png)

## rqt_graph

![İki kaplumbağanın düğüm ve topic bağlantıları](rqt_graph.png)

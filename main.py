from scraper import get_price
from data_base import db, save_price
from datetime import datetime


urls = ["https://www.pccomponentes.com/fuente-alimentacion-corsair-rme-series-rm1000e-atx-3-1-pcie-5-1-1000w-cybenetics-80-plus-gold-modular",
        "https://www.pccomponentes.com/tarjeta-grafica-msi-geforce-rtx-5070-ti-ventus-3x-oc-16gb-gddr7-reflex-2-rtx-ai-dlss4",
        "https://www.pccomponentes.com/procesador-amd-ryzen-7-9800x3d-4-7-5-2ghz",
        "https://www.pccomponentes.com/corsair-vengeance-rgb-ddr5-6000mhz-32-gb-2x16gb-cl36-memoria-dual-amd-expo-e-intel-xmp",
        "https://www.pccomponentes.com/placa-base-msi-x870e-atx-am5-pro-x870e-p-wifi-ddr5-pcie-5-0-wi-fi-7-5g-lan-rgb",
        "https://www.pccomponentes.com/disco-duro-wd-black-sn7100-1tb-disco-ssd-7250mb-s-nvme-pcie-4-0-m-2-gen4-tlc-3d-nand",
        "https://www.pccomponentes.com/torre-pc-torre-corsair-air-5400-rs-r-argb-cristal-curvo-triple-camara-negro"]

con, cur = db()
date = datetime.now().strftime("%d-%m-%Y")

for url in urls:
    name, price = get_price(url)
    save_price(cur, name, price, date)

con.commit()
con.close()

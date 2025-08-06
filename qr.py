import qrcode
features=qrcode.QRCode(version=1,box_size=40,border=3)
features.add_data('https://www.youtube.com/watch?v=HoROPCq92nE&t=535s')
features.make(fit=True)
genrateimage=features.make_image(fill_color="black",back_color="white")
genrateimage.save('image1.png')
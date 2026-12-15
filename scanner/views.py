from django.shortcuts import render
from scanner.models import QRCode
import qrcode
from django.core.files.storage import FileSystemStorage
from io import BytesIO
from django.core.files.base import ContentFile
from django.conf import settings
from pathlib import Path
from pyzbar.pyzbar import decode
from PIL import Image

def generate_qr(request):
    qr_image_url = None  # Get Request par bhi variable maujood ho (value=None)

    if request.method == 'POST': 
        # request.POST.get('field_name') yeah Form ki name attribute say value nikalta hai.
        mobile_number = request.POST.get('mobile_number') # form say number aya
        data = request.POST.get('qr_data') # form say qr text aya

        errors = {}

        if not mobile_number or len(mobile_number) != 10 or not mobile_number.isdigit():
            errors['mobile_number'] = "Please enter a valid 10-digit mobile number."

        if not data:
            errors['qr_data'] = "Please enter text to generate QR code."

        if errors:
            return render(request, 'scanner/generate.html', {'errors': errors})
       
        # Generate the QR code image with data and mobile number
        qr_content = f"{data}|{mobile_number}" # Yani QR Code scan karney par yeah donon values ek hi string ki andar milengi 
        qr = qrcode.make(qr_content) # string say qr object banao, yhan qrcode.make() function actucal qrcode generate karta hai 
        qr_image_io = BytesIO() # memory me khali file banao (disk par nahi), BytesIO memory ke andar ek temporary file jaisi jagah create karta hai.
        qr.save(qr_image_io, format='PNG') # QR ko PNG format me memory file me save karo.
        qr_image_io.seek(0) # pointer ko shuruh par le jao, warna parney par khaali image miley ga, seek() pointer ki position change karta hai, 0 ka matlab file ka starting position

        # Define the storage location for the QR code images
        qr_storage_path = settings.MEDIA_ROOT / 'qr_codes' # Django me MEDIA_ROOT ek setting hotey ha jo media files ka main storage folder define karti hai, qr_codes Ye MEDIA folder ki andar sub folder hai jhan hum QR Code images rakhna chatey hein
        fs = FileSystemStorage(location=qr_storage_path, base_url='/media/qr_codes/') # Django ka built in storage system hai jo files ko computer ki local disk par save karni ki liye use hota hai, location=qr_storage_path iska matlab file physically kis folder me save hogi, base_url='/media/qr_codes/' iska matlab hai browser mein image ko kis URL say access kia ja sakey ga

        filename = f"{data}-{mobile_number}.png" # Yhan hum image ka naam create kar rahey hein
        qr_image_content = ContentFile(qr_image_io.read(), name=filename) # qr_image_io.read() memory wali temporary file say image ka data read karta hai, ContentFile() Django ka hepler hai jo diye gaye content say file-like object banata hai, name=filename is file ko naam deta hai, qr_image_content mein ek file-like object hai jissey Django storage me save kar sakhta hai
        file_path = fs.save(filename, qr_image_content) # Ab finally QR Code image computer ke MEDIA folder mein save ho rahi hai.
        qr_image_url = fs.url(file_path) # Ab hum image ka URL generate kar rahe hain.

        # Save the QR code data and mobile number in the database
        QRCode.objects.create(data=data, mobile_number=mobile_number) # Ab hum QR Code ka data aur mobile number databse me save karrahey hein

    return render(request, 'scanner/generate.html', {'qr_image_url': qr_image_url})



def scan_qr(request):
    if request.method == 'POST':
        qr_image = request.FILES.get('qr_image') # request.FILES Django ka object hai jisme uploaded files hotey hein
        mobile_number = request.POST.get('mobile_number') # request.POST normal data ki liye hota hai

        errors = {}

        if not mobile_number or len(mobile_number) != 10 or not mobile_number.isdigit():
            errors['mobile_number'] = "Please enter a valid 10 digit mobile number."

        if not qr_image:
            errors['qr_image'] = "Please upload a QR code image."

        if errors:
            return render(request, 'scanner/scan.html', {'errors': errors})

        fs = FileSystemStorage() # Yhan hum Django ka FileSystemStorage object bna rahey hein. Iska kaam upload files ko computer ki disk par save karna hai. Yhan hum ne koi custom location nai di. Isliye Django ka Default MEDIA_ROOT use karey ga
        filename = fs.save(qr_image.name, qr_image) # Ab uploaded image ko disk par save kiya ja raha hai.
        image_path = Path(fs.location) / filename # Yeah line uploaded image ka complete file path bna rahey hai

        try:
            image = Image.open(image_path) # Image.open() Yhan pillow library ka function hai yeah uploaded image ko open karta hai
            decoded_objects = decode(image) # Ye line actual QR Code decoding karti hai.

            if decoded_objects:
                qr_content = decoded_objects[0].data.decode('utf-8').strip()
                qr_data, qr_mobile_number = qr_content.split('|')

                qr_entry = QRCode.objects.filter(
                    data=qr_data, mobile_number=qr_mobile_number
                ).first()

                if qr_entry and qr_mobile_number == mobile_number:
                    # Pehle image delete karo
                    qr_image_path = settings.MEDIA_ROOT / 'qr_codes' / f"{qr_data}-{qr_mobile_number}.png"
                    if qr_image_path.exists(): # yeah check karta hai jis location par orignal QR Code image honey chaiye, kia wahan actual file exist kartey ha
                        qr_image_path.unlink() # yeah orignal QR code image ko computer ki MEDIA folder say delete kartey hai

                    # Phir record delete karo
                    qr_entry.delete() # yeah line database mein saved QR Code record delete karti hai

                    return render(request, 'scanner/scan.html', {
                        'success': f"QR code successfully scanned! Data: {qr_data}"
                    })
                else:
                    errors['qr_image'] = "The QR code does not match the provided mobile number."
                    return render(request, 'scanner/scan.html', {'errors': errors})

        except Exception as e:
            errors['qr_image'] = f"Error processing the QR code image: {str(e)}"
            return render(request, 'scanner/scan.html', {'errors': errors})

        finally:
            # Uploaded image cleanup
            if fs.exists(filename): # yeah check karta hai ki jo uploaded temporary image hum ne save ki thi, kia wo abhi bhi storage me exist karti hai 
               fs.delete(filename) # agar file exist kartey hai toh usko delete kar deta hai

    return render(request, 'scanner/scan.html')
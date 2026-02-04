install:
	.\LeagueTray\Scripts\activate.bat
	python -m pip install --upgrade pip
	python -m pip install -r requirements.txt
	python main.py
run:
	.\LeagueTray\Scripts\activate.bat
	python main.py
buildexe:
	.\LeagueTray\Scripts\activate.bat
	python -m pip install --upgrade pip
	python -m pip install -r requirements.txt
	pyinstaller -F -w main.py 
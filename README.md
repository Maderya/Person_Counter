# Person Counter

Human Object Detection and Tracking with counter built into webapp

## Tech Used

**Vision:** OpenCV, Ultralytics, PyTorch \
**Web Framework**: Flask \
**Database**: SQlite

## System Diagram

- System Diagram
  ![System Diagram](assets/System_Diagram.png)

- Database
  ![Database](assets/Database.png)

## Requirement

This program can be run locally, requirement :\

1.  Download and install Nvidia Driver [Download Here](https://www.nvidia.com/en-us/drivers/) \
2.  Download and install CUDA Toolkit [Download Here](https://developer.nvidia.com/cuda-12-8-0-download-archive)\
3.  Download and Install Anaconda [Download Hre](https://www.anaconda.com/download) \
4.  Install all Python requirement based on **_environment.yaml_** \
    `           conda env create -f environment.yaml 
     `

**Steps**\

1.  Open project folder, and go to app/flaskr \
2.  Open **app.py**, search variable _VIDEO_PATH_ and adjust it to the absolute position of video file \
3.  Open **db.py**, search variable _DATABASE_ and _SCHEMA_ and adjust it to the absolute position of database(.db) and schema (.sql) file \
4.  Open the _flaskr_ folder using command prompt \
5.  Activate anaconda environment \
    ` conda activate "your_env_name"` \
6.  Run the app \
    `python app.py` \
7.  Copy the localhost link and paste it to your browser \
8.  Wait the page to load up \
9.  Done

**Note:** Make sure all file path are correct

**Disclaimer:** This program built and tested on Windows 10 but should also run on Linux (not tested on Linux yet)

### Debugging

1. In case of error related to SQlite library, Add .DLL file following this tutorial [Here](https://github.com/spyder-ide/spyder/issues/21731)

2. If conda command not recognized, follow this tutorial to solve it [Here](https://www.youtube.com/watch?v=UEMYJlfxTEI)

## Task Completition

1. [x] Desain Database

- [x] Data object / orang
- [x] Data Counting
- [ ] Data konfigurasi area

2. [x] Pengumpulan Dataset

- [x] Melaui video stream

3. [x] Object Detection and Tracking

- [x] Deteksi orang
- [x] Tracking and Counting
- Polygon setting : Fixed

4. [x] Counting and Tracking
5. [ ] Prediksi (Forecasting)
6. [x] Integrasi API

- [ ] Menampilkan history jumlah orang yang masuk dan keluar
- [x] Menampilkan jumlah orang yang baru saja masuk / keluar
- [x] Live video

7. [ ] Deployment

## Screenshot and Demo

- ![Screenshot 1](assets/screnshot1.png)
- ![Screenshot 2](assets/screnshot2.png)
- ![Screenshot 3](assets/screnshot3.png)
- ![Demo](assets/demo_video.mp4)

## Dataset source

- [source 1](https://www.youtube.com/watch?v=d3NL7WB4vHU)
- [source 2](https://www.youtube.com/watch?v=rwNiaWi4zOg)
- [source 3](https://www.youtube.com/watch?v=TvdJhiNo0rI)

## License

[MIT](https://choosealicense.com/licenses/mit/)

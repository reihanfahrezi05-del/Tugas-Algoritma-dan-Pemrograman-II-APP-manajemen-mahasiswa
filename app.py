import streamlit as st
import json
import re
import os


FILE_NAME = "mahasiswa.json"


class Person:
    def __init__(self, nama):
        self._nama = nama


class Mahasiswa(Person):
    def __init__(self, nim, nama, ipk):
        super().__init__(nama)
        self.__nim = nim
        self.__ipk = ipk

    def get_nim(self):
        return self.__nim

    def get_nama(self):
        return self._nama

    def get_ipk(self):
        return self.__ipk


def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


def bubble_sort(data):
    n = len(data)

    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j]["nim"] > data[j + 1]["nim"]:
                data[j], data[j + 1] = data[j + 1], data[j]

    return data


def linear_search(data, nim):
    for item in data:
        if item["nim"] == nim:
            return item
    return None


st.set_page_config(
    page_title="Manajemen Mahasiswa",
    layout="wide"
)

st.title("🎓 Manajemen Data Mahasiswa")

data = load_data()

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Tambah Data",
        "Lihat Data",
        "Cari Data",
        "Urutkan Data"
    ]
)

if menu == "Tambah Data":

    st.subheader("Tambah Mahasiswa")

    nim = st.text_input("NIM")
    nama = st.text_input("Nama")
    ipk = st.number_input(
        "IPK",
        min_value=0.0,
        max_value=4.0,
        step=0.01
    )

    if st.button("Simpan"):

        try:

            if not re.match(r'^\d{5}$', nim):
                raise Exception("NIM harus 5 digit")

            data.append({
                "nim": nim,
                "nama": nama,
                "ipk": ipk
            })

            save_data(data)

            st.success("Data berhasil disimpan")

        except Exception as e:
            st.error(str(e))


elif menu == "Lihat Data":

    st.subheader("Daftar Mahasiswa")

    if len(data) == 0:
        st.warning("Belum ada data")
    else:
        st.dataframe(data)


elif menu == "Cari Data":

    st.subheader("Pencarian Mahasiswa")

    cari = st.text_input("Masukkan NIM")

    if st.button("Cari"):

        hasil = linear_search(data, cari)

        if hasil:
            st.success("Data ditemukan")
            st.write(hasil)
        else:
            st.error("Data tidak ditemukan")


elif menu == "Urutkan Data":

    st.subheader("Sorting Data")

    if st.button("Bubble Sort Berdasarkan NIM"):

        data = bubble_sort(data)

        save_data(data)

        st.success("Data berhasil diurutkan")
        st.dataframe(data)
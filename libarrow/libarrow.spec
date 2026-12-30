# Based on EPEL 10 libarrow-17.0.0-10 (Fedora dist-git f0a5edcd3f42).
%global debug_package %{nil}
Name:           libarrow
Version:        17.0.0
Release:        11%{?dist}
Summary:        A toolbox for accelerated data interchange and in-memory processing
License:        Apache-2.0
URL:            https://arrow.apache.org/
Source0:        https://archive.apache.org/dist/arrow/arrow-%{version}/apache-arrow-%{version}.tar.gz
# The release tarball omits the arrow-testing submodule. Use its Arrow 17
# revision for the IPC metadata forward-compatibility test.
Source1:        https://raw.githubusercontent.com/apache/arrow-testing/735ae7128d571398dd798d7ff004adebeb342883/data/forward-compatibility/schema_v6.arrow
# FMA can round interpolated quantiles 1 ULP differently from the reference
# on EL10 (apache/arrow#12681). Adapt apache/arrow#55744 with std::nextafter
# because Arrow 17 lacks AssertWithinUlp. Keep the default compiler flags.
Patch0:         arrow-17-quantile-ulp.patch
ExcludeArch:    %{ix86} %{arm}
Requires:       %{name}-doc = %{version}-%{release}

BuildRequires:  boost-devel
BuildRequires:  brotli-devel
BuildRequires:  bzip2-devel
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  gflags-devel
BuildRequires:  gmock-devel
BuildRequires:  gtest-devel
BuildRequires:  libzstd-devel
BuildRequires:  lz4-devel
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  rapidjson-devel
BuildRequires:  re2-devel
BuildRequires:  snappy-devel
BuildRequires:  utf8proc-devel
BuildRequires:  xsimd-devel
BuildRequires:  zlib-devel
# Declare the build tools here instead of importing the wheel build minima
# from pyproject.toml (NumPy 1.25 and setuptools_scm 8, unavailable on EL9).
BuildRequires:  python3-devel
BuildRequires:  python3-Cython
BuildRequires:  python3-numpy
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools_scm
BuildRequires:  python3-wheel
BuildRequires:  pyproject-rpm-macros
# PyArrow tests. On EL9 python3-pandas is available from derkuci/Fedora-CentOS.
BuildRequires:  python3-cffi
BuildRequires:  python3-hypothesis
BuildRequires:  python3-pandas
BuildRequires:  python3-pytest
BuildRequires:  python3-pytz

# Private libraries in site-packages are not system SONAME providers.
%global __provides_exclude (^libarrow_python(_[^.]+)?|.cpython-.*)\\.so.*$
%global __requires_exclude ^libarrow_python(_[^.]+)?\\.so.*$

%description
Apache Arrow defines a language-independent columnar memory
format for flat and hierarchical data, organized for efficient
analytic operations on modern hardware like CPUs and GPUs. The
Arrow memory format also supports zero-copy reads for lightning-
fast data access without serialization overhead

%files
%{_libdir}/libarrow.so.*

%package doc
Summary:        Documentation files for Apache Arrow C++
BuildArch:      noarch

%description doc
Documentation files for Apache Arrow C++.

%files doc
%license LICENSE.txt
%doc README.md NOTICE.txt
# CMake installs another copy of the same files under /usr/share/doc/arrow.
%exclude %{_docdir}/arrow/

%package devel
Summary:        Libraries and header files for Apache Arrow C++
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       brotli-devel
Requires:       bzip2-devel
Requires:       libzstd-devel
Requires:       lz4-devel
Requires:       rapidjson-devel
Requires:       re2-devel
Requires:       snappy-devel
Requires:       utf8proc-devel
Requires:       zlib-devel

%description devel
Libraries and header files for Apache Arrow C++.

%files devel
%dir %{_includedir}/arrow/
     %{_includedir}/arrow/*
%exclude %{_includedir}/arrow/dataset/
%exclude %{_includedir}/arrow/acero/
%{_libdir}/cmake/Arrow/
%{_libdir}/libarrow.so
%{_libdir}/pkgconfig/arrow.pc
%{_libdir}/pkgconfig/arrow-compute.pc
%{_libdir}/pkgconfig/arrow-csv.pc
%{_libdir}/pkgconfig/arrow-filesystem.pc
%{_libdir}/pkgconfig/arrow-json.pc
%{_datadir}/arrow/gdb/gdb_arrow.py
%{_datadir}/gdb/auto-load%{_libdir}/libarrow.so.*-gdb.py

%package dataset-libs
Summary:        C++ library to read and write semantic datasets
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-doc = %{version}-%{release}

%description dataset-libs
This package contains the libraries for Apache Arrow dataset.

%files dataset-libs
%{_libdir}/libarrow_dataset.so.*

%package dataset-devel
Summary:        Libraries and header files for Apache Arrow dataset
Requires:       %{name}-acero-devel%{?_isa} = %{version}-%{release}
Requires:       %{name}-dataset-libs%{?_isa} = %{version}-%{release}

%description dataset-devel
Libraries and header files for Apache Arrow dataset.

%files dataset-devel
%dir %{_includedir}/arrow/dataset/
     %{_includedir}/arrow/dataset/*
%{_libdir}/cmake/ArrowDataset/*.cmake
%{_libdir}/libarrow_dataset.so
%{_libdir}/pkgconfig/arrow-dataset.pc

%package acero-libs
Summary:        C++ library for Apache Arrow Acero
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-doc = %{version}-%{release}

%description acero-libs
This package contains the libraries for Apache Arrow Acero.

%files acero-libs
%{_libdir}/libarrow_acero.so.*

%package acero-devel
Summary:        Libraries for Apache Arrow Acero
Requires:       %{name}-devel%{?_isa} = %{version}-%{release}
Requires:       %{name}-acero-libs%{?_isa} = %{version}-%{release}

%description acero-devel
Libraries and header files for Apache Arrow Acero.

%files acero-devel
%{_includedir}/arrow/acero/
%{_libdir}/cmake/ArrowAcero/*.cmake
%{_libdir}/libarrow_acero.so
%{_libdir}/pkgconfig/arrow-acero.pc

%package python-libs
Summary:        Python integration library for Apache Arrow
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-numpy

%description python-libs
This package contains the Python integration library for Apache Arrow.

%files python-libs
%{python3_sitearch}/pyarrow/libarrow_python.so

%package python-devel
Summary:        Libraries and header files for Python integration library
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-devel%{?_isa} = %{version}-%{release}
Requires:       %{name}-python-libs%{?_isa} = %{version}-%{release}
Requires:       python3-devel

%description python-devel
Libraries and header files for Python integration library for Apache Arrow.

%files python-devel
%dir %{python3_sitearch}/pyarrow/include/arrow/python
     %{python3_sitearch}/pyarrow/include/arrow/python/*

%package -n python3-pyarrow-core
Summary:        Python library for Apache Arrow without Parquet
Requires:       %{name}-python-libs%{?_isa} = %{version}-%{release}
Conflicts:      python3-pyarrow

%description -n python3-pyarrow-core
Python bindings for Apache Arrow with CSV, IPC, Compute and Dataset support,
built without Parquet or Thrift.

%files -n python3-pyarrow-core -f %{pyproject_files}
%exclude %{python3_sitearch}/pyarrow/lib_api.h
%exclude %{python3_sitearch}/pyarrow/include

%package -n python3-pyarrow-devel
Summary:        Development files for python3-pyarrow-core
Requires:       python3-pyarrow-core%{?_isa} = %{version}-%{release}
Requires:       %{name}-python-devel%{?_isa} = %{version}-%{release}

%description -n python3-pyarrow-devel
Development files for Python extensions using PyArrow.

%files -n python3-pyarrow-devel
%{python3_sitearch}/pyarrow/lib_api.h
%{python3_sitearch}/pyarrow/include
%exclude %{python3_sitearch}/pyarrow/include/arrow/python

%prep
%autosetup -p0 -n apache-arrow-%{version}
# EL9's setuptools_scm 7 uses write_to relative to the project root (..),
# not version_file relative to python/. Limit discovery to the Python package
# so benchmarks, examples and build scripts do not end up in site-packages.
sed -i -e 's/^version_file = /write_to = /' \
       -e "s|'pyarrow/_generated_version.py'|'python/pyarrow/_generated_version.py'|" \
       -e '/^where = /a include = ["pyarrow*"]' python/pyproject.toml

# Arrow 17 misses the Parquet marker on these Acero and Dataset tests.
pushd python/pyarrow/tests
sed -i '/^def test_scan(/i @pytest.mark.parquet' test_acero.py
sed -i '/^def test_write_dataset_parquet_without_encryption(/i @pytest.mark.parquet' test_dataset_encryption.py
sed -i -e '/^def test_parquet_dataset_filter(/i @pytest.mark.parquet' \
       -e '/^def test_write_dataset_preserve_field_metadata(/i @pytest.mark.parquet' \
       -e '/^def test_write_dataset_write_page_index(/i @pytest.mark.parquet' \
       -e '/^def test_checksum_write_dataset_read_dataset_to_table(/i @pytest.mark.parquet' \
       -e '/^def test_make_write_options_error(/i @pytest.mark.parquet' test_dataset.py
# Linux does not imply jemalloc here: the C++ build uses the system allocator.
sed -i 's/^should_have_jemalloc = .*/should_have_jemalloc = False/' test_memory.py
popd

%build
pushd cpp
# Arrow 17 exports an unconditional Parquet dependency from both CMake
# configs even with ARROW_PARQUET=OFF. This breaks PyArrow and downstream
# find_package(ArrowDataset) before they can link to the Parquet-free libraries.
sed -i '/^find_dependency(Parquet)$/d' src/arrow/{acero/ArrowAcero,dataset/ArrowDataset}Config.cmake.in
%cmake -GNinja \
  -DARROW_DEPENDENCY_SOURCE=SYSTEM \
  -DARROW_BUILD_STATIC=OFF \
  -DARROW_BUILD_TESTS=ON \
  -DARROW_JEMALLOC=OFF \
  -DARROW_SIMD_LEVEL=NONE \
  -DARROW_CSV=ON \
  -DARROW_COMPUTE=ON \
  -DARROW_DATASET=ON \
  -DARROW_IPC=ON \
  -DARROW_JSON=ON \
  -DARROW_PARQUET=OFF \
  -DARROW_WITH_THRIFT=OFF \
  -DARROW_WITH_BROTLI=ON \
  -DARROW_WITH_BZ2=ON \
  -DARROW_WITH_LZ4=ON \
  -DARROW_WITH_SNAPPY=ON \
  -DARROW_WITH_ZLIB=ON \
  -DARROW_WITH_ZSTD=ON \
  -DARROW_USE_CCACHE=OFF \
  -DCMAKE_UNITY_BUILD=ON \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo
%cmake_build
# Build PyArrow against this build's CMake exports, not a system libarrow.
DESTDIR="$PWD/stage" %__cmake --install "%{__cmake_builddir}"
popd

pushd python
export CMAKE_PREFIX_PATH="$PWD/../cpp/stage%{_prefix}"
export PYARROW_WITH_PARQUET=0
export PYARROW_WITH_PARQUET_ENCRYPTION=0
export PYARROW_PARALLEL=%{_smp_build_ncpus}
%pyproject_wheel
popd

%install
pushd cpp
%cmake_install
# Keep the GoogleTest support library in the build tree, not in the RPMs.
rm -f %{buildroot}%{_libdir}/libarrow_testing.so* %{buildroot}%{_libdir}/pkgconfig/arrow-testing.pc
rm -rf %{buildroot}%{_libdir}/cmake/ArrowTesting
popd

pushd python
%pyproject_install
%pyproject_save_files pyarrow
# Keep the suite in the wheel build tree for %%check. Arrow 17's
# PYARROW_INSTALL_TESTS=0 still installs tests with setuptools discovery.
# Remove the test extension before RPM collects debug information.
pushd %{buildroot}%{python3_sitearch}/pyarrow
rm -rf tests conftest.py __pycache__/conftest.* _pyarrow_cpp_tests.* src/arrow/python/python_test.*
popd
# libarrow-python-libs owns this library. RPM 4.16 still adds its build-id
# link to the core package with %%exclude, so remove it from the input list.
sed -i -E -e '\@/pyarrow/(tests(/|$)|(__pycache__/)?conftest\.)@d' \
          -e '\@/pyarrow/(_pyarrow_cpp_tests\.|src/arrow/python/python_test\.)@d' \
          -e '\@/pyarrow/libarrow_python\.so$@d' %{pyproject_files}
popd

%check
install -Dm 0644 %{SOURCE1} testing/data/forward-compatibility/schema_v6.arrow
export ARROW_TEST_DATA="$PWD/testing/data"
export PYTHON=%{python3}
pushd cpp
%ctest
popd

# PyArrow tests import pyarrow.tests and its compiled test extension.
pushd python/build/lib.*
# Threaded CSV and group-by tests need more than one worker.
export OMP_NUM_THREADS=2
export LD_LIBRARY_PATH="%{buildroot}%{_libdir}"
# Cython examples link against the freshly built libarrow.
export PYARROW_TEST_LD_PATH="$LD_LIBRARY_PATH"
PYTHONPATH="$PWD" %{python3} -s -m pytest -q pyarrow/tests
popd

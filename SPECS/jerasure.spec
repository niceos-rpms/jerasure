%global         _disable_static  1

Name:           jerasure
Version:        2.0
Release:        1%{?dist}
Summary:        Forward error correction erasure channel library
Summary(ru):    Библиотека кодов стираний для прямой коррекции ошибок

License:        BSD-3-Clause
URL:            http://jerasure.org/jerasure/jerasure
Source0:        %{name}-%{version}.tar

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libgf-complete-devel
BuildRequires:  libtool
BuildRequires:  make

%description
Jerasure is a modular, fast and flexible library implementing erasure codes
(forward error correction) for the binary erasure channel. It is used in
storage systems such as Swift and Ceph to add fault tolerance.

%description -l ru
Jerasure — модульная, быстрая и гибкая библиотека кодов стираний (прямая
коррекция ошибок) для двоичного канала стираний. Используется в системах
хранения данных (например, Swift и Ceph) для повышения отказоустойчивости.

%package        -n lib%{name}
Summary:        Forward error correction erasure channel library
Summary(ru):    Библиотека кодов стираний для прямой коррекции ошибок

%description -n lib%{name}
Shared libraries provided by %{name}.

%description -l ru -n lib%{name}
Разделяемые библиотеки, поставляемые %{name}.

%package        -n lib%{name}-devel
Summary:        Forward error correction erasure development files
Summary(ru):    Файлы для разработки %{name}
Requires:       lib%{name} = %{version}-%{release}

%description -n lib%{name}-devel
Development files for lib%{name}: headers and the linker symlink.

%description -l ru -n lib%{name}-devel
Файлы для разработки lib%{name}: заголовочные файлы и линковочная ссылка.

%package        examples
Summary:        Examples for %{name}
Summary(ru):    Примеры для %{name}
Requires:       lib%{name} = %{version}-%{release}

%description -n %{name}-examples
Examples and utilities shipped with %{name}.

%description -l ru -n %{name}-examples
Примеры и утилиты, поставляемые вместе с %{name}.

%prep
%autosetup -n %{name}-%{version}

%build
autoreconf -fi

%configure \
    --disable-static \
    --disable-silent-rules \
    --disable-rpath

%make_build

%install
%make_install

# RU: Переименовываем бинарники, чтобы не конфликтовали по общим именам.
# EN: Rename binaries to avoid conflicts with generic names.
if [ -x %{buildroot}%{_bindir}/decoder ]; then
  mv %{buildroot}%{_bindir}/decoder %{buildroot}%{_bindir}/%{name}-decoder
fi
if [ -x %{buildroot}%{_bindir}/encoder ]; then
  mv %{buildroot}%{_bindir}/encoder %{buildroot}%{_bindir}/%{name}-encoder
fi

%ldconfig_scriptlets -n lib%{name}

%files
%license COPYING*
%doc README* ChangeLog* NEWS*

%files -n lib%{name}
%{_libdir}/*.so.*

%files -n lib%{name}-devel
%{_includedir}/*
%{_libdir}/*.so

%files -n %{name}-examples
%{_bindir}/cauchy_01
%{_bindir}/cauchy_02
%{_bindir}/cauchy_03
%{_bindir}/cauchy_04
%{_bindir}/jerasure_01
%{_bindir}/jerasure_02
%{_bindir}/jerasure_03
%{_bindir}/jerasure_04
%{_bindir}/jerasure_05
%{_bindir}/jerasure_06
%{_bindir}/jerasure_07
%{_bindir}/jerasure_08
%{_bindir}/liberation_01
%{_bindir}/reed_sol_01
%{_bindir}/reed_sol_02
%{_bindir}/reed_sol_03
%{_bindir}/reed_sol_04
%{_bindir}/reed_sol_test_gf
%{_bindir}/reed_sol_time_gf
%{_bindir}/%{name}-decoder
%{_bindir}/%{name}-encoder

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 2.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)

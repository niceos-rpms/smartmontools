Name:           smartmontools
Version:        7.5
Release:        1%{?dist}
Summary:        Control and monitoring of hard disk health
Summary(ru):    Контроль и мониторинг состояния жёстких дисков

License:        GPL-2.0-only
URL:            https://www.smartmontools.org/
Source0:        https://downloads.sourceforge.net/smartmontools/smartmontools-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
smartmontools is a set of utilities for monitoring and managing the health of
hard drives and SSDs using SMART. The tools smartctl and smartd can query drive
information, run self-tests, and provide notifications about potential problems.
ATA/SATA and SCSI/SAS devices are supported, as well as some USB bridge devices.

%description -l ru
smartmontools — набор утилит для мониторинга и управления состоянием HDD и SSD с
использованием SMART. Утилиты smartctl и smartd позволяют получать информацию о
накопителях, запускать самотесты и настраивать уведомления о потенциальных
проблемах. Поддерживаются устройства ATA/SATA и SCSI/SAS, а также некоторые
внешние накопители через USB-мосты.

%package devel
Summary:        Development files for smartmontools
Summary(ru):    Файлы разработки для smartmontools
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains development-related files shipped by smartmontools that
may be useful for integrating or extending drive database handling.

%description -l ru -n %{name}-devel
Подпакет devel содержит файлы, полезные для разработчиков и интеграции (например,
части базы данных накопителей), поставляемые smartmontools.

%prep
%autosetup

%build
%configure \
    --docdir=/usr/share/doc/%{name}-%{version}
%make_build

%install
%make_install

%files
%license COPYING
%doc README
/usr/sbin/smartctl
/usr/sbin/smartd
/usr/sbin/update-smart-drivedb
/usr/share/man/man8/*
%config(noreplace) /etc/smartd.conf
%config(noreplace) /etc/smartd_warning.sh
/usr/lib/systemd/system/smartd.service
/usr/share/man/man5/smartd.conf.5.gz
/usr/share/smartmontools/drivedb.h
/usr/share/doc/%{name}-%{version}


%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 7.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)

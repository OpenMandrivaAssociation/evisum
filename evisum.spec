%define devname %mklibname -d evisum

%define	efl_version 1.29.0
Summary:	Enlightenment System Monitor
Name:		evisum
Version:	3.0.0
Release:	1
License:	GPLv2+
Group:		Graphical desktop/Enlightenment
URL:		https://www.enlightenment.org/
Source:		https://download.enlightenment.org/rel/apps/%{name}/%{name}-%{version}.tar.xz

BuildRequires:	e
BuildRequires:  meson
BuildRequires:	pkgconfig(efl) >= %{efl_version}

Requires:	efl >= %{efl_version}
Requires: e >= 0.28.0

%description
Enlightenment System Monitor

%package -n %{devname}
Summary:        Development files for %{name}
Requires:	%{name} = %{EVRD}

%description -n %{devname}
This package contains development files for %{name}.

%files
%doc %{_datadir}/evisum/COPYING
%doc %{_datadir}/evisum/CREDITS
%doc %{_datadir}/doc/experience/
%doc %{_datadir}/evisum/AUTHORS
%{_bindir}/%{name}
%{_bindir}/enigmatic*
%{_bindir}/experience
%{_libdir}/libenigmatic_client.so.0
%{_libdir}/libenigmatic_client.so.%{version}
%{_datadir}/applications/evisum.desktop
%{_datadir}/applications/experience.desktop
%{_iconsdir}/hicolor/*x*/apps/evisum.png
%{_datadir}/evisum/themes/
%{_iconsdir}/hicolor/*x*/apps/evisum_cpu.png
%{_iconsdir}/hicolor/*x*/apps/evisum_mem.png
%{_iconsdir}/hicolor/scalable/apps/evisum.svg
%{_iconsdir}/hicolor/scalable/apps/experience.svg

%files -n %{devname}
%{_includedir}/enigmatic/
%{_libdir}/libenigmatic_client.so
%{_libdir}/pkgconfig/enigmatic_client.pc

#----------------------------------------------------------------------------

%prep
%autosetup -p1

%meson

%build
%meson_build

%install
%meson_install

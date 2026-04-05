Summary:	Recursive structural transfer module for Apertium
Summary(pl.UTF-8):	Moduł rekurencyjnego transferu strukturalnego dla Apertium
Name:		apertium-recursive
Version:	1.2.1
Release:	1
License:	GPL v2+
Group:		Applications/Text
Source0:	https://github.com/apertium/apertium-recursive/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	79b05275dd0b334e73df63f1f49e1cbd
URL:		https://www.apertium.org/
BuildRequires:	apertium-devel >= 3.8.2
BuildRequires:	autoconf >= 2.61
BuildRequires:	automake
BuildRequires:	libicu-devel
BuildRequires:	libstdc++-devel
BuildRequires:	libxml2-devel >= 1:2.6.17
BuildRequires:	lttoolbox-devel >= 3.7.0
BuildRequires:	pkgconfig
BuildRequires:	utf8cpp-devel
Requires:	apertium >= 3.8.2
Requires:	lttoolbox >= 3.7.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Recursive structural transfer module for Apertium.

%description -l pl.UTF-8
Moduł rekurencyjnego transferu strukturalnego dla Apertium.

%prep
%setup -q

%build
%{__aclocal}
%{__autoconf}
%{__autoheader}
%{__automake}
%configure
%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%{__sed} -E -i -e '1s,#!\s*/usr/bin/env\s+bash(\s|$),#!/bin/bash\1,' \
      $RPM_BUILD_ROOT%{_bindir}/apertium-validate-trx

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS README
%attr(755,root,root) %{_bindir}/random-path
%attr(755,root,root) %{_bindir}/rtx-comp
%attr(755,root,root) %{_bindir}/rtx-decomp
%attr(755,root,root) %{_bindir}/rtx-proc
%attr(755,root,root) %{_bindir}/apertium-validate-trx
%{_pkgconfigdir}/apertium-recursive.pc
%dir %{_datadir}/apertium-recursive
%{_datadir}/apertium-recursive/trx.dtd

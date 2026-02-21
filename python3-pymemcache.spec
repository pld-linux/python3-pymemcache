#
# Conditional build:
%bcond_with	doc	# Sphinx documentation (files missing in sdist)
%bcond_without	tests	# unit tests

Summary:	A comprehensive, fast, pure Python memcached client
Summary(pl.UTF-8):	W pełni funkcjonalny, szybki klient memcached w czystym Pythonie
Name:		python3-pymemcache
Version:	4.0.0
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/pymemcache/
Source0:	https://files.pythonhosted.org/packages/source/p/pymemcache/pymemcache-%{version}.tar.gz
# Source0-md5:	1feca786d1a0d52d351caea298aec2cb
Patch0:		pymemcache-tests.patch
URL:		https://pypi.org/project/pymemcache/
BuildRequires:	python3-modules >= 1:3.7
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	python3-faker >= 15.1.0
BuildRequires:	python3-gevent >= 22.10.1
BuildRequires:	python3-pytest >= 7.1.1
BuildRequires:	python3-pytest-cov >= 4.0.0
BuildRequires:	python3-zstd >= 1.5.2.5
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%if %{with doc}
BuildRequires:	python3-sphinx_rtd_theme >= 1.0.0
BuildRequires:	python3-sphinxcontrib-apidoc >= 0.3.0
BuildRequires:	python3-sphinxcontrib-napoleon >= 0.7
BuildRequires:	sphinx-pdg-3 >= 5.2.1
%endif
Requires:	python3-modules >= 1:3.6
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A comprehensive, fast, pure-Python memcached client. pymemcache
supports the following features:
- Complete implementation of the memcached text protocol.
- Connections using UNIX sockets, or TCP over IPv4 or IPv6.
- Configurable timeouts for socket connect and send/recv calls.
- Access to the "noreply" flag, which can significantly increase the
  speed of writes.
- Flexible, modular and simple approach to serialization and
  deserialization.
- The (optional) ability to treat network and memcached errors as
  cache misses.

%description -l pl.UTF-8
W pełni funkcjonalny, szybki klient memcached w czystym Pythonie.
pymemcache ma następujące cechy:
- pełna implementacja protokołu tekstowego memcached
- połączenia przy użyciu gniazd uniksowych lub TCP po IPv4 lub IPv6
- konfigurowalne limity czasu dla łączenia z gniazdami oraz wywołań
  send/recv
- dostęp do flagi "noreply", która może znacząco przyspieszyć zapisy
- elastyczne, modularne podejście do serializacji i deserializacji
- (opcjonalna) możliwość traktowania błędów sieci i memcached jako
  braki trafień w pamięci podręcznej.

%package apidocs
Summary:	API documentation for Python pymemcache module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona pymemcache
Group:		Documentation

%description apidocs
API documentation for Python pymemcache module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona pymemcache.

%prep
%setup -q -n pymemcache-%{version}
%patch -P0 -p1

%build
%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS=pytest_cov.plugin \
%{__python3} -m pytest pymemcache --ignore pymemcache/test/test_benchmark.py
%endif

%if %{with doc}
%{__make} -C docs html \
	SPHINXBUILD=sphinx-build-3
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc ChangeLog.rst README.rst
%{py3_sitescriptdir}/pymemcache
%{py3_sitescriptdir}/pymemcache-%{version}-py*.egg-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/*
%endif

Name:           perl-HTTP-CookieJar
Version:        0.014
Release:        1%{?dist}
Summary:        Minimalist HTTP user agent cookie jar
Summary(ru):    Минималистичное хранилище cookie для HTTP-клиента
License:        Apache-2.0
URL:            https://metacpan.org/release/HTTP-CookieJar
Source0:        https://cpan.metacpan.org/modules/by-module/HTTP/HTTP-CookieJar-%{version}.tar.gz
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Сборочные зависимости
# EN: Build dependencies
BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.17

# RU: Зависимости модуля (используется в рантайме)
# EN: Module dependencies (used at runtime)
BuildRequires:  perl(Carp)
BuildRequires:  perl(HTTP::Date)
BuildRequires:  perl(Mozilla::PublicSuffix)
BuildRequires:  perl(parent)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

# RU: Тестовые зависимости
# EN: Test dependencies
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(HTTP::Request)
BuildRequires:  perl(HTTP::Response)
BuildRequires:  perl(lib)
BuildRequires:  perl(Test::Deep)
BuildRequires:  perl(Test::More) >= 0.96
BuildRequires:  perl(Test::Requires)
BuildRequires:  perl(Time::Local)
BuildRequires:  perl(URI)

# RU: Явные рантайм-зависимости (минимально необходимые; без “лишних”)
# EN: Explicit runtime dependencies (minimal required set; no extras)
Requires:       perl(HTTP::Date)
Requires:       perl(URI)

# RU: Mozilla::PublicSuffix полезен, но не обязателен для базовой работы — оставляем как Suggests.
# EN: Mozilla::PublicSuffix is useful but not strictly required for basic operation — keep as Suggests.
Suggests:       perl(Mozilla::PublicSuffix)

%description
HTTP::CookieJar implements a minimalist HTTP user agent cookie jar, conforming
to RFC 6265. It is suitable for lightweight clients and libraries that need a
predictable cookie store with minimal dependencies.

%description -l ru
HTTP::CookieJar реализует минималистичное хранилище cookie для HTTP-клиента в
соответствии с RFC 6265. Подходит для лёгких клиентов и библиотек, которым
нужно предсказуемое cookie-хранилище с минимальными зависимостями.

%prep
%autosetup -p1 -n HTTP-CookieJar-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
make pure_install DESTDIR=%{buildroot}
%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
make test

%files -f %{name}.files
%license LICENSE
%doc Changes CONTRIBUTING.mkdn README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.014-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)

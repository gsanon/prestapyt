"""Basic tests for prestapyt library."""

import pytest

from prestapyt import (
    PrestaShopAuthenticationError,
    PrestaShopWebService,
    PrestaShopWebServiceDict,
    PrestaShopWebServiceError,
)


class TestImports:
    """Test that all imports work correctly."""

    def test_import_prestashop_webservice(self):
        """Test that PrestaShopWebService can be imported."""
        assert PrestaShopWebService is not None

    def test_import_prestashop_webservice_dict(self):
        """Test that PrestaShopWebServiceDict can be imported."""
        assert PrestaShopWebServiceDict is not None

    def test_import_errors(self):
        """Test that error classes can be imported."""
        assert PrestaShopWebServiceError is not None
        assert PrestaShopAuthenticationError is not None


class TestPrestaShopWebService:
    """Test PrestaShopWebService class."""

    def test_initialization(self):
        """Test that PrestaShopWebService can be instantiated."""
        api_url = "http://localhost:8080/api"
        api_key = "TEST_KEY"
        prestashop = PrestaShopWebService(api_url, api_key)
        assert prestashop._api_url == "http://localhost:8080/api/"
        assert prestashop._api_key == api_key

    def test_url_normalization_adds_trailing_slash(self):
        """Test that URL normalization adds trailing slash."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY")
        assert prestashop._api_url == "http://localhost:8080/api/"

    def test_url_normalization_adds_api_path(self):
        """Test that URL normalization adds /api/ path."""
        prestashop = PrestaShopWebService("http://localhost:8080", "KEY")
        assert prestashop._api_url == "http://localhost:8080/api/"

    def test_debug_mode(self):
        """Test that debug mode can be enabled."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY", debug=True)
        assert prestashop.debug is True

    def test_verbose_mode(self):
        """Test that verbose mode can be enabled."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY", verbose=True)
        assert prestashop.verbose is True

    def test_version_compatibility_check(self):
        """Test version compatibility checking."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY")
        # Should not raise for compatible versions
        assert prestashop._check_version("1.7.0.0") is True
        assert prestashop._check_version("1.6.0.0") is True

    def test_validate_query_options_supported(self):
        """Test query option validation with supported options."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY")
        options = {
            "filter": "[id]=[1|5]",
            "display": "[firstname,lastname]",
            "limit": 10,
        }
        assert prestashop._validate_query_options(options) is True

    def test_validate_query_options_unsupported(self):
        """Test query option validation with unsupported options."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY")
        options = {"unsupported_param": "value"}
        with pytest.raises(PrestaShopWebServiceError):
            prestashop._validate_query_options(options)

    def test_options_to_querystring(self):
        """Test conversion of options dict to query string."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY")
        options = {"display": "[firstname,lastname]", "filter[id]": "[1|5]"}
        querystring = prestashop._options_to_querystring(options)
        assert "display=%5Bfirstname%2Clastname%5D" in querystring
        assert "filter%5Bid%5D=%5B1%7C5%5D" in querystring


class TestPrestaShopWebServiceDict:
    """Test PrestaShopWebServiceDict class."""

    def test_initialization(self):
        """Test that PrestaShopWebServiceDict can be instantiated."""
        api_url = "http://localhost:8080/api"
        api_key = "TEST_KEY"
        prestashop = PrestaShopWebServiceDict(api_url, api_key)
        assert prestashop._api_url == "http://localhost:8080/api/"
        assert prestashop._api_key == api_key

    def test_inherits_from_base_class(self):
        """Test that PrestaShopWebServiceDict inherits from PrestaShopWebService."""
        prestashop = PrestaShopWebServiceDict("http://localhost:8080/api", "KEY")
        assert isinstance(prestashop, PrestaShopWebService)


class TestErrorHandling:
    """Test error handling."""

    def test_prestashop_webservice_error(self):
        """Test PrestaShopWebServiceError exception."""
        error = PrestaShopWebServiceError(
            "Test error", error_code=400, ps_error_msg="PS error", ps_error_code=1
        )
        assert error.msg == "Test error"
        assert error.error_code == 400
        assert error.ps_error_msg == "PS error"
        assert error.ps_error_code == 1

    def test_prestashop_authentication_error(self):
        """Test PrestaShopAuthenticationError exception."""
        error = PrestaShopAuthenticationError("Auth failed", error_code=401)
        assert error.msg == "Auth failed"
        assert error.error_code == 401
        assert isinstance(error, PrestaShopWebServiceError)

    def test_check_status_code_success(self):
        """Test status code checking for successful responses."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY")
        assert prestashop._check_status_code(200, b"") is True
        assert prestashop._check_status_code(201, b"") is True

    def test_check_status_code_unauthorized(self):
        """Test status code checking for 401 Unauthorized."""
        prestashop = PrestaShopWebService("http://localhost:8080/api", "KEY")
        with pytest.raises(PrestaShopAuthenticationError):
            prestashop._check_status_code(401, b"")


class TestDataConversion:
    """Test data conversion utilities."""

    def test_dict2xml_import(self):
        """Test that dict2xml module can be imported."""
        from prestapyt import dict2xml

        assert dict2xml.dict2xml is not None

    def test_xml2dict_import(self):
        """Test that xml2dict module can be imported."""
        from prestapyt import xml2dict

        assert xml2dict.xml2dict is not None
        assert xml2dict.ET2dict is not None

from setuptools import setup
import setup_translate

pkg = 'Extensions.LogoManager'
setup(name='enigma2-plugin-extensions-logomanager',
       version='3.0',
       description='manage logos to display at boottime or radiomode',
       package_dir={pkg: 'LogoManager'},
       packages=[pkg],
       package_data={pkg: ['images/*.png', '*.png', '*.xml', 'locale/*/LC_MESSAGES/*.mo', 'logodir_hdd/moon_radio.mvi', 'plugin.png', 'LICENSE', 'maintainer.info']},
       cmdclass=setup_translate.cmdclass,  # for translation
      )

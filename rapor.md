# Android derleme doğrulaması (run 50976330495, #11)

## Dosya
737595565 bayt
boyut MB: 703

## Sürümler
    minSdkVersion = 23
    compileSdkVersion = 36
    targetSdkVersion = 36
        classpath 'com.android.tools.build:gradle:8.13.0'
distributionUrl=https\://services.gradle.org/distributions/gradle-8.14.3-all.zip

## package / versionCode / targetSdk (bundletool dump manifest)
<manifest xmlns:android="http://schemas.android.com/apk/res/android" android:compileSdkVersion="36" android:compileSdkVersionCodename="16" android:versionCode="11" android:versionName="1.0" package="com.dynastysiege" platformBuildVersionCode="36" platformBuildVersionName="16">
  <uses-sdk android:minSdkVersion="23" android:targetSdkVersion="36"/>

## İzinler
  <uses-permission android:name="android.permission.INTERNET"/>
  <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
  <uses-permission android:name="com.android.vending.BILLING"/>
  <uses-permission android:name="com.google.android.gms.permission.AD_ID"/>
  <uses-permission android:name="android.permission.ACCESS_ADSERVICES_AD_ID"/>
  <uses-permission android:name="android.permission.WAKE_LOCK"/>
  <uses-permission android:name="com.dynastysiege.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION"/>

## Manifest ayarları
  <application android:allowBackup="true" android:appCategory="0" android:appComponentFactory="androidx.core.app.CoreComponentFactory" android:extractNativeLibs="false" android:icon="@mipmap/ic_launcher" android:label="@string/app_name" android:roundIcon="@mipmap/ic_launcher_round" android:supportsRtl="true" android:theme="@style/AppTheme">
    <activity android:configChanges="0x00000ff4" android:exported="true" android:label="@string/title_activity_main" android:launchMode="2" android:name="com.dynastysiege.MainActivity" android:screenOrientation="6" android:theme="@style/AppTheme.NoActionBarLaunch">
    <provider android:authorities="com.dynastysiege.fileprovider" android:exported="false" android:grantUriPermissions="true" android:name="androidx.core.content.FileProvider">
    <meta-data android:name="com.google.android.gms.ads.APPLICATION_ID" android:value="ca-app-pub-3940256099942544~3347511713"/>
    <property android:name="android.window.PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY" android:value="true"/>
    <activity android:configChanges="0x000005b0" android:exported="false" android:name="com.android.billingclient.api.ProxyBillingActivity" android:theme="@android:style/Theme.Translucent.NoTitleBar"/>
    <activity android:configChanges="0x000005b0" android:exported="false" android:name="com.android.billingclient.api.ProxyBillingActivityV2" android:theme="@android:style/Theme.Translucent.NoTitleBar"/>
    <provider android:authorities="com.dynastysiege.androidx-startup" android:exported="false" android:name="androidx.startup.InitializationProvider">
    <activity android:exported="false" android:name="com.google.android.gms.common.api.GoogleApiActivity" android:theme="@android:style/Theme.Translucent.NoTitleBar"/>
    <activity android:configChanges="0x00000fb0" android:enableOnBackInvokedCallback="false" android:exported="false" android:name="com.google.android.gms.ads.AdActivity" android:theme="@android:style/Theme.Translucent"/>
    <provider android:authorities="com.dynastysiege.mobileadsinitprovider" android:exported="false" android:initOrder="100" android:name="com.google.android.gms.ads.MobileAdsInitProvider"/>
    <service android:enabled="true" android:exported="false" android:name="com.google.android.gms.ads.AdService"/>
    <activity android:configChanges="0x00000fb0" android:exported="false" android:name="com.google.android.gms.ads.OutOfContextTestingActivity"/>
    <activity android:excludeFromRecents="true" android:exported="false" android:launchMode="2" android:name="com.google.android.gms.ads.NotificationHandlerActivity" android:taskAffinity="" android:theme="@android:style/Theme.Translucent.NoTitleBar"/>
    <service android:directBootAware="false" android:enabled="@bool/enable_system_alarm_service_default" android:exported="false" android:name="androidx.work.impl.background.systemalarm.SystemAlarmService"/>
    <service android:directBootAware="false" android:enabled="@bool/enable_system_job_service_default" android:exported="true" android:name="androidx.work.impl.background.systemjob.SystemJobService" android:permission="android.permission.BIND_JOB_SERVICE"/>
    <service android:directBootAware="false" android:enabled="@bool/enable_system_foreground_service_default" android:exported="false" android:name="androidx.work.impl.foreground.SystemForegroundService"/>
    <receiver android:directBootAware="false" android:enabled="true" android:exported="false" android:name="androidx.work.impl.utils.ForceStopRunnable$BroadcastReceiver"/>
    <receiver android:directBootAware="false" android:enabled="false" android:exported="false" android:name="androidx.work.impl.background.systemalarm.ConstraintProxy$BatteryChargingProxy">
    <receiver android:directBootAware="false" android:enabled="false" android:exported="false" android:name="androidx.work.impl.background.systemalarm.ConstraintProxy$BatteryNotLowProxy">
    <receiver android:directBootAware="false" android:enabled="false" android:exported="false" android:name="androidx.work.impl.background.systemalarm.ConstraintProxy$StorageNotLowProxy">
    <receiver android:directBootAware="false" android:enabled="false" android:exported="false" android:name="androidx.work.impl.background.systemalarm.ConstraintProxy$NetworkStateProxy">
    <receiver android:directBootAware="false" android:enabled="false" android:exported="false" android:name="androidx.work.impl.background.systemalarm.RescheduleReceiver">
    <receiver android:directBootAware="false" android:enabled="@bool/enable_system_alarm_service_default" android:exported="false" android:name="androidx.work.impl.background.systemalarm.ConstraintProxyUpdateReceiver">
    <receiver android:directBootAware="false" android:enabled="true" android:exported="true" android:name="androidx.work.impl.diagnostics.DiagnosticsReceiver" android:permission="android.permission.DUMP">
    <receiver android:directBootAware="false" android:enabled="true" android:exported="true" android:name="androidx.profileinstaller.ProfileInstallReceiver" android:permission="android.permission.DUMP">
    <service android:exported="false" android:name="com.google.android.datatransport.runtime.backends.TransportBackendDiscovery">
    <service android:exported="false" android:name="com.google.android.datatransport.runtime.scheduling.jobscheduling.JobInfoSchedulerService" android:permission="android.permission.BIND_JOB_SERVICE">
    <receiver android:exported="false" android:name="com.google.android.datatransport.runtime.scheduling.jobscheduling.AlarmManagerSchedulerBroadcastReceiver"/>
    <service android:directBootAware="true" android:exported="false" android:name="androidx.room.MultiInstanceInvalidationService"/>
    <activity android:exported="false" android:name="com.google.android.play.core.common.PlayCoreDialogWrapperActivity" android:stateNotNeeded="true" android:theme="@style/Theme.PlayCore.Transparent"/>

## Kenardan kenara (assets/capacitor.config.json)
{
	"appId": "com.dynastysiege",
	"appName": "Dynasty Siege",
	"webDir": "www",
	"backgroundColor": "#000000",
	"android": {
		"backgroundColor": "#000000",
		"adjustMarginsForEdgeToEdge": "force"
	},
	"ios": {
		"backgroundColor": "#000000",
		"contentInset": "never"
	}
}

## .so listesi (AAB)
yerel .so yok

## AAB girdi sayısı / assets özeti
754144646                     2551 files
    226 base/assets/public/ses
     64 base/assets/public/canli
      2 base/assets/public/acilis
      1 base/assets/public/sw.js
      1 base/assets/public/simge_maskable_512.png
      1 base/assets/public/simge_512.png
      1 base/assets/public/simge_48.png
      1 base/assets/public/simge_192.png
      1 base/assets/public/simge_180.png
      1 base/assets/public/simge_1024.png
      1 base/assets/public/plugins
      1 base/assets/public/manifest.webmanifest
      1 base/assets/public/index.html
      1 base/assets/public/cordova_plugins.js
      1 base/assets/public/cordova.js

## Modül boyutları (AAB içi, sıkıştırılmış MB; Play sınırı: temel modül 500 MB, asset pack 1,5 GB, toplam 4 GB)
     633.7 MB  gorsel_paket
      69.2 MB  base
       0.0 MB  files
       0.0 MB  BundleConfig.pb
       0.0 MB  BUNDLE-METADATA
--- gorsel_paket giriş sayısı: 1715 ; base'te kalan görsel: 0

## Boyut dağılımı (AAB girdileri, sıkıştırılmış bayt)
     463.8 MB   1109 dosya  .ktx2(assets/ktx)
     164.5 MB    582 dosya  .webp
      32.1 MB     39 dosya  .mp4
      29.7 MB    226 dosya  .mp3
       6.0 MB      3 dosya  .dex
       5.0 MB    252 dosya  .png
       0.9 MB      3 dosya  .html
       0.4 MB      1 dosya  .wasm
       0.1 MB    218 dosya  .xml
       0.1 MB      7 dosya  .js
       0.1 MB      5 dosya  .pb
       0.0 MB     43 dosya  .version
       0.0 MB     23 dosya  .properties
       0.0 MB     23 dosya  .json
       0.0 MB      8 dosya  .kotlin_builtins
--- klasör bazında (assets/public/*)
     463.8 MB  assets/ktx
      29.7 MB  ses
      26.4 MB  canli
       7.2 MB  assets/kl
       6.9 MB  assets/k
       6.7 MB  assets/kozmetik
       2.9 MB  assets/harita_stage3_kis.webp
       2.7 MB  assets/harita_stage1_tam.webp
       2.7 MB  acilis
       2.6 MB  assets/harita_stage3_tam.webp
       2.2 MB  assets/harita_stage2_tam.webp
       2.2 MB  assets/harita_stage1_gece.webp
       2.2 MB  assets/anim_kh_zafer_velmora.webp
       2.0 MB  assets/anim_kh_zafer_thorgar.webp
       1.9 MB  assets/harita_stage2_firtina.webp

## En büyük 15 girdi
754144646                     2551 files
  8438904  1970-01-01 00:00   base/dex/classes.dex
  8153052  1970-01-01 00:00   base/dex/classes3.dex
  5126933  1970-01-01 00:00   gorsel_paket/assets/public/assets/kozmetik/kizilay_tac_giyme.mp4
  4610145  1970-01-01 00:00   gorsel_paket/assets/public/assets/ktx/anim_kh_zafer_velmora.ktx2
  4423732  1970-01-01 00:00   gorsel_paket/assets/public/assets/ktx/anim_kh_zafer_thorgar.ktx2
  4209178  1970-01-01 00:00   base/assets/public/canli/harita_stage1_canli.mp4
  3889092  1970-01-01 00:00   gorsel_paket/assets/public/assets/ktx/anim_kh_zafer_aldric.ktx2
  3852591  1970-01-01 00:00   base/assets/public/canli/tablo_stage4_tam.mp4
  3807170  1970-01-01 00:00   gorsel_paket/assets/public/assets/ktx/anim_kh_zafer_sarya.ktx2
  3190929  1970-01-01 00:00   base/assets/public/canli/harita_stage3_canli.mp4
  3100915  1970-01-01 00:00   base/assets/public/index.html
  3066206  1970-01-01 00:00   gorsel_paket/assets/public/assets/harita_stage3_kis.webp
  2886240  1970-01-01 00:00   gorsel_paket/assets/public/assets/ktx/anim_kule_maden_dal_darphane_bekle.ktx2
  2869752  1970-01-01 00:00   gorsel_paket/assets/public/assets/harita_stage1_tam.webp
  2825491  1970-01-01 00:00   gorsel_paket/assets/public/assets/ktx/anim_kule_simyaci_dal_veba_saldiri.ktx2

## Bağımlılık sürümleri (play-billing, ads, ump)
androidx.core:core-splashscreen:1.0.1
androidx.core:core:1.0.0 -> 1.15.0 (*)
androidx.core:core:1.1.0 -> 1.15.0 (*)
androidx.core:core:1.10.1 -> 1.15.0 (*)
androidx.core:core:1.13.0 -> 1.15.0
androidx.core:core:1.13.0 -> 1.15.0 (*)
androidx.core:core:1.15.0 (*)
androidx.core:core:1.15.0 (c)
androidx.core:core:1.2.0 -> 1.15.0 (*)
androidx.core:core:1.3.0 -> 1.15.0 (*)
androidx.core:core:1.6.0 -> 1.15.0 (*)
androidx.core:core:1.9.0 -> 1.15.0 (*)
androidx.webkit:webkit:1.12.1
androidx.webkit:webkit:1.12.1 (*)
com.android.billingclient:billing:9.0.0
com.android.billingclient:billing:9.0.0 (*)
com.google.android.gms:play-services-ads-api:24.7.0
com.google.android.gms:play-services-ads-identifier:18.0.0
com.google.android.gms:play-services-ads:24.7.+ -> 24.7.0
com.google.android.ump:user-messaging-platform:3.1.0 -> 3.2.0 (*)

## Evrensel APK (bundletool, imzasız) ve 16 KB denetimi
WARNING: The APKs won't be signed and thus not installable unless you also pass a keystore via the flag --ks. See the command help for more information.
universal.apk 741320758 bayt
--- zipalign -c -P 16 -v 4 (özet)
741080027 transport-backend-cct.properties (OK - compressed)
741080137 transport-runtime.properties (OK - compressed)
741080249 user-messaging-platform.properties (OK - compressed)
Verification successful
zipalign çıkış kodu: 0
--- aapt2 dump badging
package: name='com.dynastysiege' versionCode='11' versionName='1.0' platformBuildVersionName='16' platformBuildVersionCode='36' compileSdkVersion='36' compileSdkVersionCodename='16'
targetSdkVersion:'36'
uses-permission: name='android.permission.INTERNET'
uses-permission: name='android.permission.ACCESS_NETWORK_STATE'
uses-permission: name='com.android.vending.BILLING'
uses-permission: name='com.google.android.gms.permission.AD_ID'
uses-permission: name='android.permission.ACCESS_ADSERVICES_AD_ID'
uses-permission: name='android.permission.WAKE_LOCK'
uses-permission: name='com.dynastysiege.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION'
application-label:'Dynasty Siege'
launchable-activity: name='com.dynastysiege.MainActivity'  label='Dynasty Siege' icon=''
--- APK içi .so
yok
--- kaynak/dex: aapt2 dump resources hata sayısı
aapt2 çıkış: 0 ; stderr satırı: 0
--- www dosyaları APK'da
2019
--- www kaynak dosya sayısı
2016
--- sıfır boyutlu www dosyası
## Süre
221 sn (derleme adımları dahil, kurulum hariç)
temel modul 69 MB (<150)

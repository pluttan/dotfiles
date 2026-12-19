-- ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖋𝖎𝖑𝖊 nvim/lua/plugins/utils/im-autoswitch.lua ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
--  ⢰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷  pluttan@dotfiles
--  ⢸⡏⠉⣩⡉⠉⠉⠉⠉⠉⠉⢹⣿
--  ⢸⡇⠀⠙⢿⣦⠀⠀⠀⠀⠀⢸⣿  \file   nvim/lua/plugins/utils/im-autoswitch.lua
--  ⢸⡇⠀⢴⠟⠁⢠⣤⣤⣤⡄⢸⣿  \brief  Load im-autoswitch only where the im-select tool exists
--  ⠸⣷⣶⣶⣶⣶⣶⣶⣶⣶⣶⣾⡿  \date   28.02.2026, 19.12.2026

-- ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖋𝖚𝖓𝖈𝖙𝖎𝖔𝖓 im_select_path ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹
--  \function   im_select_path
--  \details    im-select exists only on macOS: brew puts it in /opt/homebrew/bin, old installs used
--              /usr/local/bin. Without it every mode change would spawn a shell for nothing.

	local function im_select_path()
		local found = vim.fn.exepath("im-select")
		if found ~= "" then
			return found
		end
		if vim.fn.executable("/usr/local/bin/im-select") == 1 then
			return "/usr/local/bin/im-select"
		end
		return nil
	end

-- ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖋𝖚𝖓𝖈𝖙𝖎𝖔𝖓 im_select_path ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

local im_select = im_select_path()

return {
	"pluttan/im-autoswitch.nvim",
	cond = im_select ~= nil,
	config = function()
		require("im-autoswitch").setup({
			im_select_command = im_select,
			default_im = "com.apple.keylayout.US",
			set_previous_im_on_enter = true,
			debug = false,
		})
	end,
}

-- ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹ 𝖊𝖓𝖉 𝖋𝖎𝖑𝖊 nvim/lua/plugins/utils/im-autoswitch.lua ⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹⊹

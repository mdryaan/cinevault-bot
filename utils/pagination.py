import discord
from typing import Callable, Awaitable


class PaginationView(discord.ui.View):
    def __init__(
        self,
        fetch_page: Callable[[int], Awaitable[discord.Embed]],
        total_pages: int,
        current_page: int = 1,
        timeout: float = 120.0,
    ):
        super().__init__(timeout=timeout)
        self.fetch_page = fetch_page
        self.total_pages = total_pages
        self.current_page = current_page
        self._update_buttons()

    def _update_buttons(self):
        self.first_button.disabled = self.current_page <= 1
        self.prev_button.disabled = self.current_page <= 1
        self.next_button.disabled = self.current_page >= self.total_pages
        self.last_button.disabled = self.current_page >= self.total_pages
        self.page_label.label = f"{self.current_page} / {self.total_pages}"

    @discord.ui.button(label="⏮", style=discord.ButtonStyle.secondary, custom_id="first")
    async def first_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.current_page = 1
        self._update_buttons()
        await self._go_to_page(interaction)

    @discord.ui.button(label="◀", style=discord.ButtonStyle.primary, custom_id="prev")
    async def prev_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.current_page = max(1, self.current_page - 1)
        self._update_buttons()
        await self._go_to_page(interaction)

    @discord.ui.button(label="1 / 1", style=discord.ButtonStyle.secondary, custom_id="page", disabled=True)
    async def page_label(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer()

    @discord.ui.button(label="▶", style=discord.ButtonStyle.primary, custom_id="next")
    async def next_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.current_page = min(self.total_pages, self.current_page + 1)
        await self._go_to_page(interaction)

    @discord.ui.button(label="⏭", style=discord.ButtonStyle.secondary, custom_id="last")
    async def last_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.current_page = self.total_pages
        await self._go_to_page(interaction)

    async def _go_to_page(self, interaction: discord.Interaction):
        self._update_buttons()
        embed = await self.fetch_page(self.current_page)
        await interaction.response.edit_message(embed=embed, view=self)

    async def on_timeout(self):
        for item in self.children:
            item.disabled = True

    @classmethod
    def single_page(cls) -> "PaginationView":
        async def noop(page: int) -> discord.Embed:
            return discord.Embed()

        view = cls(noop, total_pages=1, current_page=1)
        for item in view.children:
            item.disabled = True
        return view
